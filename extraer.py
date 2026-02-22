import asyncio
from playwright.async_api import async_playwright

URL = "https://www.fctv33.monster/es"
OUTPUT = "partidos_explicativo.txt"


async def extraer_links():
    resultados = []

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()
        await page.goto(URL, timeout=60000)
        await page.wait_for_timeout(5000)

        enlaces = await page.query_selector_all("a")

        for a in enlaces:
            href = await a.get_attribute("href")
            texto = await a.inner_text()

            if href and "monster" in href:
                resultados.append((texto.strip(), href.strip()))

        await browser.close()

    with open(OUTPUT, "w", encoding="utf-8") as f:
        for texto, href in resultados:
            f.write(f"{texto}\n{href}\n\n")

    return len(resultados)
