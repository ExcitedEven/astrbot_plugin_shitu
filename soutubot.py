import asyncio
import os
from pathlib import Path
from playwright.async_api import async_playwright


class Soutubot:
    """Soutubot搜索引擎客户端类，用于在soutubot.moe网站上进行以图搜本操作。"""

    URL = "https://soutubot.moe"

    # API返回数据中的键名常量
    TITLE = "title"
    PREVIEW_IMAGE_URL = "previewImageUrl"

    def __init__(self):
        """初始化Soutubot实例。"""

    async def _ensure_browser(self):
        """确保系统已安装Chromium浏览器，如果未安装则自动安装。

        使用async_playwright尝试启动Chromium，如果失败则通过命令行自动安装。
        """
        async with async_playwright() as p:
            try:
                b = await p.chromium.launch()
                await b.close()
            except Exception:
                print("缺少 Chromium，正在自动安装…")
                os.system("playwright install chromium")

    async def do_search(self, image_path: Path) -> dict:
        """使用指定的图片在Soutubot网站进行搜索。

        Args:
            image_path (Path): 要搜索的图片文件路径

        Returns:
            dict: 搜索结果数据[{"title": "标题", "previewImageUrl": "图片URL", others...},{...}]
        """
        await self._ensure_browser()
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto(self.URL, timeout=10_000)

            # 等待并获取搜索API的响应
            async with page.expect_response(lambda r: "/api/search" in r.url and r.status == 200) as resp_info:
                await page.set_input_files('input[type="file"]', str(image_path))

            data = await (await resp_info.value).json()
            await browser.close()
            return data["data"]


async def main():
    soutubot = Soutubot()
    result = await soutubot.do_search("test.jpg")
    num = 3
    # 根据num的值动态输出相应数量的结果
    for i in range(min(num, len(result))):
        print(result[i][Soutubot.TITLE], result[i][Soutubot.PREVIEW_IMAGE_URL])


# ---------------- demo ----------------
if __name__ == "__main__":
    asyncio.run(main())
