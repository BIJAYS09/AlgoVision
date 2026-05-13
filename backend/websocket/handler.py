"""
WebSocket Handler
─────────────────
Handles real-time animation streaming:
- streaming steps to frontend
- pause / resume
- speed synchronization
"""
import asyncio
import json
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from services.langgraph_workflow import run_pipeline

websocket_router = APIRouter()


@websocket_router.websocket("/ws/visualize")
async def visualize_websocket(websocket: WebSocket):
    await websocket.accept()

    try:
        # Receive initial request
        data = await websocket.receive_text()
        request = json.loads(data)
        user_input = request.get("query", "")
        speed = request.get("speed", 2.0)  # steps per second

        # Notify client: pipeline starting
        await websocket.send_json({"type": "pipeline_start", "message": "Running agent pipeline..."})

        # Run the full LangGraph pipeline
        result = await run_pipeline(user_input)

        if result.get("error"):
            await websocket.send_json({"type": "error", "message": result["error"]})
            return

        # Send metadata first
        await websocket.send_json({
            "type": "metadata",
            "algorithm": result["algorithm"],
            "category": result["category"],
            "pseudocode": result["pseudocode"],
            "time_complexity": result["time_complexity"],
            "space_complexity": result["space_complexity"],
            "explanation": result["algo_explanation"],
            "visualizer_type": result["visualizer_type"],
            "total_steps": result["total_steps"],
        })

        # Stream animation steps
        instructions = result.get("animation_instructions", [])
        paused = False
        step_index = 0

        while step_index < len(instructions):
            # Check for control messages (non-blocking)
            try:
                msg = await asyncio.wait_for(websocket.receive_text(), timeout=0.05)
                control = json.loads(msg)
                if control.get("action") == "pause":
                    paused = True
                elif control.get("action") == "resume":
                    paused = False
                elif control.get("action") == "speed":
                    speed = float(control.get("value", speed))
                elif control.get("action") == "seek":
                    step_index = int(control.get("step", step_index))
                    continue
            except asyncio.TimeoutError:
                pass

            if paused:
                await asyncio.sleep(0.1)
                continue

            # Send the current step
            instruction = instructions[step_index]
            await websocket.send_json({
                "type": "step",
                "step": step_index,
                **instruction,
            })

            step_index += 1
            delay = 1.0 / max(speed, 0.1)
            await asyncio.sleep(delay)

        await websocket.send_json({"type": "complete", "message": "Visualization complete"})

    except WebSocketDisconnect:
        pass
    except Exception as e:
        try:
            await websocket.send_json({"type": "error", "message": str(e)})
        except Exception:
            pass
