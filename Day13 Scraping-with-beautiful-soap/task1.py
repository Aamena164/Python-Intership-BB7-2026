from bs4 import BeautifulSoup

html_content="""
<div class="profile-card">
    <h2 id="name">Aman Gupta</h2>
    <p class="role">Software Engineer</p>
    <p class="location">Pune,India</p>
    
</div>
"""
    
soup=BeautifulSoup(html_content,"html.parser")    
name=soup.find(id="name")
role=soup.find(class_="role")

print("Name:",name.text)
print("Role:",role.text)