from camoufox.sync_api import Camoufox

URL = "https://www.leilaoimovel.com.br/encontre-seu-imovel?s=&tipo=2%2C20&venda=4%2C8&estado=32%2C31%2C41%2C33%2C43%2C42%2C35&desconto_min=35&desconto_max=100&preco_min=35000&preco_max=900000&ordem=discount_d"

with Camoufox(headless=True, humanize=True) as nav:
    pag = nav.new_page()
    try:
        pag.goto(URL, wait_until="domcontentloaded", timeout=60000)
    except Exception as e:
        print("ERRO GOTO:", str(e)[:300])
    pag.wait_for_timeout(15000)
    print("TITULO:", pag.title())
    print("TEXTO:", pag.inner_text("body")[:1500])
