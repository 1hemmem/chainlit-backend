# # This is a simple example of a chainlit app.
#
# from chainlit import (
#     AskUserMessage,
#     Message,
#     InputAudioChunk,
#     on_chat_start,
#     on_message,
#     on_audio_chunk,
#     on_audio_start,
#     on_audio_end,
# )
# from chainlit.callbacks import on_audio_end
#
#
# @on_chat_start
# async def main():
#     print("chat has started")
#     res = await AskUserMessage(content="What is your name?", timeout=30).send()
#     if res:
#         print(
#             f"Your name is: {res['output']}.\nChainlit installation is working!\nYou can now start building your own chainlit apps!",
#         )
#         await Message(
#             content=f"Your name is: {res['output']}.\nChainlit installation is working!\nYou can now start building your own chainlit apps!",
#         ).send()
#
#
# @on_message
# async def main(message: Message):
#     content = message.content
#     print("#" * 50)
#     print(f"you said : {content}")
#     # do something
#     await Message(content=f"You said: {content}").send()
#
#
# @on_audio_start
# async def audio_start_function():
#     print("hey hey audio started")
#
#
# @on_audio_chunk
# async def on_audio_chunk(chunk: InputAudioChunk):
#     print(f"Received audio chunk: {len(chunk.data)} bytes")
#
#
# @on_audio_end
# async def audio_end_event():
#     print("#" * 50)
#     print("audio end !!!!")
#
#
# # @on_chat_start
# # async def main():
# #
# #     await Message(content="Say something!").send()
# This is an enhanced chainlit app that processes audio data
import numpy as np
import wave
import os
from datetime import datetime
from chainlit import Message, on_audio_chunk, on_audio_end, on_audio_start

# Global variables to store audio data
audio_chunks = []


@on_audio_start
async def audio_satrt():
    print("audio record started")


@on_audio_chunk
async def on_audio_chunk_(chunk):
    # Store the raw audio data
    audio_chunks.append(chunk.data)
    print(f"Received chunk: {len(chunk.data)} bytes")


@on_audio_end
async def audio_end_event():
    global audio_chunks

    if not audio_chunks:
        print("No audio data received!")
        return

    # Combine all audio chunks
    combined_audio = b"".join(audio_chunks)

    # Create a unique filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"recorded_audio_{timestamp}.wav"

    # Save audio to file
    with open(filename, "wb") as f:
        f.write(combined_audio)

    print(f"Audio saved to {filename}, size: {len(combined_audio)} bytes")

    await Message(content=f"Audio saved as {filename}").send()

    # Clear chunks for next recording
    audio_chunks.clear()
