import requests as req
from bs4 import BeautifulSoup as bsp
import os

def get_html(page_id: int) -> str:
    """Fetches and returns the HTML content of the specified page."""
    url = 'https://books.toscrape.com/catalogue/page-' + str(page_id) + '.html'
    res = req.get(url)
    res.encoding='utf-8'
    if res.status_code == 200:
        full_html = res.text


    title_box=[]
    price_box=[]

    soup = bsp(full_html,'html.parser')
    titles = soup.find_all('a')
    for i in titles:
        #print(i.get('title'))
        if i.get('title') is not None:
            title_box.append(i.get('title'))

    prices = soup.find_all('p',class_ ='price_color')
    for j in prices:
        #print(j.text)
        if j.text is not None :

            # removing the currency type
            price = j.text[1:]  

            # coverting to float
            price = float(price)
            price_box.append(price)

    # data extract is done as below

    extract_html =''
    title_extract=[]
    price_extract=[]
    for j in range(1,51):
        url = 'https://books.toscrape.com/catalogue/page-' + str(j) + '.html'
        res = req.get(url)
        res.encoding='utf-8'
        if res.status_code==200:
            extract_html = extract_html + res.text +'\n'
    
    soup = bsp(extract_html,'html.parser')
    titles = soup.find_all('a')
    for i in titles:
        #print(i.get('title'))
        if i.get('title') is not None:
            title_extract.append(i.get('title'))

    prices = soup.find_all('p',class_ ='price_color')
    for j in prices:
        #print(j.text)
        if j.text is not None :

            # removing the currency type
            price = j.text[1:]  

            # coverting to float
            price = float(price)
            price_extract.append(price)

    if os.path.exists("data.txt"):
            pass
    else:
        f = open('data.txt','x')
        f.close()
    f = open('data.txt','a')
    for i in range(len(title_box)):
        a = str(price_box[i]) + ' ' +str(title_box[i]) + '\n'
        f.write(a)
    f.close()

    return full_html
