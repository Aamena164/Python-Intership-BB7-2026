from bs4 import BeautifulSoup

html_menu="""
<ul class="nav_link">
    <li><a href="/home">Home</a></li>
    <li><a href="/about">About Us</a>/li>
    <li><a href="/contact">Conntacts</a></li>
</ul>    
"""
soup=BeautifulSoup(html_menu,"html.parser")
links=soup.find_all("a")

for link in links:
    print(link.get("href"))
