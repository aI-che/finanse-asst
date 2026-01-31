import requests
from bs4 import BeautifulSoup

def convert_currency(amount, from_currency , to_currency):
    url = f"https://api.frankfurter.app/latest?from={from_currency}&to={to_currency}"
    try:
        result = requests.get(url)

        if result.status_code != 200:
            print(" Error: Could not connect to currency API.")
            return

        data = result.json()

        if 'rates' in data and to_currency in data['rates']:
            rate = data['rates'][to_currency]
            total_result = rate * amount

            print(f" Current Rate : 1 {from_currency} = {rate} {to_currency}")
            print(f" Result: {amount} {from_currency} = {total_result:.2f} {to_currency}")
        else:
            print(" Error: Invalid currency code entered.")
            
    except Exception as e:
      print(f" An error occurred: {e}")

def convert_gold(gold_type):

    url = f"https://bigpara.hurriyet.com.tr/altin/{gold_type}-fiyati/"
    

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, "html.parser")
            price_tag = soup.find("span", {"class": "text-2"})
            

            if not price_tag:
                 price_tag = soup.find("span", {"class": "value"})

            if price_tag:
                raw_price_text = price_tag.text.strip()
                clean_price = raw_price_text.replace(".", "").replace(",", ".")
                unit_price = float(clean_price) 
                amount = float(input(f"Enter amount: "))
                total_price = unit_price * amount
               
                print(f"{int(amount)} {gold_type.replace('-', ' ').title()}: {total_price} TL")
            else:
                print(f" Price tag not found.")
        else:
           print(f" Connection failed. Error Code: {response.status_code}")
            
    except Exception as e:
        print(f" An error occurred: {e}")



while(True):
    print("---FINANCE ASSISTANT---")
    print("1. Convert Currency")
    print("2. Calculate Gold Price")
    print("q. Quit")
    main_choice = input("Choice: ") 
    match main_choice:
        case "1":
             print(f"Enter amount")
             amount = float(input())
             print(f"Currency on hand")
             from_currency = input().upper()
             print(f"Currency to be converted to")
             to_currency = input().upper()
             convert_currency(amount,from_currency,to_currency)
            
        case "2":
            print("1. Gram Altin")
            print("2. Çeyrek Altin")
            print("3. Yarim Altin")
            print("4. Tam Altin")

            choice = input("Choice: ")
            
            match choice:
                case "1":
                    convert_gold("gram-altin")
                case "2":
                    convert_gold("ceyrek-altin")
                case "3":
                    convert_gold("yarim-altin")
                case "4":
                    convert_gold("tam-altin")
                case _:
                    print("try again")

        case "q":
            print("exiting...")
            break
            
        case _:
            print("invalid choice , try again")

    input("Press enter for continue")