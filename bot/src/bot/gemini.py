from google import genai
from google.genai import types
import os
import asyncio


class Gemini:

    def __init__(self, filepath):
        self.client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY"),
        )
        self.filepath = filepath

    def _photo_to_raw_bytes(self):
        raw_bytes = None
        with open(self.filepath, "rb") as file:
            raw_bytes = file.read()
        return types.Part.from_bytes(data=raw_bytes, mime_type="image/jpeg")

    @property
    def prompt(self):
        return [
            "По этой этикетке сделай следующее: "
            "1. расшифруй Е-добавки и скрытый сахар"
            "2. оценни вред/пользу (по шкале от 0 - 5, где 5 самое вредное);"
            "3. дай персонализированные советы (аллергии, диеты);"
            "4. порекомендуй более здоровые аналоги"
            "Распиши все пользователю в максимально понятном виде"
            "Если ты понимаешь что на фото не этикетка (или этикетка не пищевого продукта), то ответь следующей фразой: 'Присланная вами фотография не является этикеткой или имеет очень плохое качество'"
            "Напиши ответ не сильно большим - НЕ БОЛЕЕ 4096 СИМВОЛОВ (НЕ УПОМИНАЙ ПРО ЭТО В ОТВЕТЕ)",
            self._photo_to_raw_bytes(),
        ]

    async def get_info(self):
        response = await asyncio.to_thread(
            self.client.models.generate_content,
            model="gemini-2.5-flash",
            contents=self.prompt,
        )
        if len(response.text) > 4096:
            separator_index = 4096
            for i in range(len(response.text), -1, -1):
                if response.text[i] == "\n":
                    separator_index = i
            return [response.text[:separator_index], response.text[separator_index:]]

        return [response.text]
