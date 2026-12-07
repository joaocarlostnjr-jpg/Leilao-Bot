from playwright.sync_api import sync_playwright

URL = "https://www.leilaoimovel.com.br/encontre-seu-imovel?s=&tipo=2%2C20&venda=4%2C8&estado=32%2C31%2C41%2C33%2C43%2C42%2C35&desconto_min=35&desconto_max=100&preco_min=35000&preco_max=900000&ordem=discount_d"

with sync_playwright() as p:
    nav = p.chromium.launch()
    ctx = nav.new_context(locale="pt-BR", user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36")
    pag = ctx.new_page()

    def log(r):
        ct = r.headers.get("content-type", "")
        if "json" in ct:
            try:
                corpo = r.text()[:600]
            except Exception:
                corpo = "(sem corpo)"
            print("JSON", r.status, r.url, "\n", corpo, "\n---")

    pag.on("response", log)
    resp = pag.goto(URL, wait_until="networkidle")
    pag.wait_for_timeout(5000)
    print("STATUS:", resp.status)
    print("TITULO:", pag.title())
    print("TEXTO:", pag.inner_text("body")[:1500])
    nav.close()
