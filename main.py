import requests
from bs4 import BeautifulSoup

#my_request = requests.get("https://www.staples.com/acer-aspire-lite-al15-15-6-laptop-intel-core-n150-4gb-ram-128gb-ssd-windows-11-home-nx-de1aa-001/product_24675760?ivid=Pg%3AP1%3BPl%3AS%3BPt%3A3M%3BCmp%3AAcerLaptopDeal")
my_request = requests.get("https://www.staples.com/hp-17-3-fhd-laptop-intel-core-i3-n305-8gb-ram-512gb-ssd-9-5-hours-battery-windows-11-home/product_24631637")

#my_request = requests.get("http://localhost:8000/")
my_soup = BeautifulSoup(my_request._content, 'html.parser')

#print(my_soup.find("div", class_="price-info__price_selection"))
print(my_soup.find("div", id="priceInfoContainer").find("span").parent.contents[1])