import requests
from bs4 import BeautifulSoup

class Laptop:
    LAPTOPS = {}

    def __init__(self, url):
        self.url = url
        parser = None
        try:
            parser = BeautifulSoup(requests.get(url)._content, 'html.parser')
            self.isValid = True
        except:
            self.isValid = False
        try:
            self.price = parser.find("div", id="priceInfoContainer").find("span").parent.contents[1]
        except:
            self.price = "Not Found"
        try:
            self.name = parser.find("h1", id="product_title").find("span").contents[0].rstrip(' ,')
            Laptop.LAPTOPS[self.name] = self
        except:
            self.name = "Not Found"
            #prevents laptops without parsed names overwritting eachother, would be better written if accessing latops by key was needed in the program
            Laptop.LAPTOPS[self.name + str(len(Laptop.LAPTOPS))] = self
        try:
            self.rating = parser.find("div", class_="sc-mad84n-1 ciHhIC").contents[0] + "/5 stars"
        except:
            self.rating = "Not Found"

        #Even if the url is valid, it may be for a different website or page and no info can be found
        #There is no reason to tell the user seperately that all three things weren't found
        if(self.name == "Not Found" and self.price == "Not Found" and self.rating == "Not Found"):
            self.isValid = False
            print("Request failed or could not be parsed, url may be invalid")

    def __str__(self):
        return f"{self.name}\nPrice: {self.price}\nRating: {self.rating}"
    
    __repr__ = __str__


def main():
    print("Laptop Suggestions:\n")
    Laptop("https://www.staples.com/hp-17-3-fhd-laptop-intel-core-i3-n305-8gb-ram-512gb-ssd-9-5-hours-battery-windows-11-home/product_24631637")
    Laptop("https://www.staples.com/hp-omnibook-5-16-touchscreen-laptop-intel-core-ultra-7-255u-16gb-ddr5-ram-1tb-pcie-ssd-windows-11-home-b5px1ua-aba/product_24681966")
    #Laptop("https://www.staples.com/hp-omnibook-5-16-2k-laptop-copilot-pc-amd-ryzen-ai-5-340-16gb-ram-512gb-ssd-16-75-hours-battery-windows-11-home/product_24634978")
    #Laptop("https://www.staples.com/hp-probook-4-g1i-16-laptop-intel-core-ultra-7-255u-16gb-ram-512gb-ssd-windows-11-pro-bb3r1ut-aba/product_24675879")
    Laptop("https://www.staples.com/acer-aspire-lite-al15-15-6-laptop-intel-core-n150-4gb-ram-128gb-ssd-windows-11-home-nx-de1aa-001/product_24675760?ivid=Pg%3AP1%3BPl%3AS%3BPt%3A3M%3BCmp%3AAcerLaptopDeal")
    [print(x, end="\n\n") for x in Laptop.LAPTOPS.values()]

    url = input("Enter a url for a laptop webpage on staples.com or quit:\n")
    while(url != "quit"):
        laptop = Laptop(url)
        if(laptop.isValid):
            print(laptop)
        url = input("\nEnter a url for a laptop webpage on staples.com or quit:\n")


if __name__ == "__main__":
    main()