import os
import requests 
import datetime
from user_agent import generate_user_agent

ua = generate_user_agent()[0]
n = 0

class Box:
    def __init__(self):
        self.f = 'mail.txt'
    
    def menu(self):
        print("\n" + "="*30)
        print("        MailBox")
        print("="*30)
        print("1. New")
        print("2. Read") 
        print("3. Del")
        print("4. Info")
        print("5. Quit")
        print("="*30)
    
    def new(self):
        print("\nMaking...")
        try:
            if os.path.exists(self.f):
                os.remove(self.f)
            
            url = 'https://api.internal.temp-mail.io/api/v3/email/new'
            data = {'name': 'x', 'domain': 'greencafe24.com'}
            h = {'User-Agent': ua}
            r = requests.post(url, data=data, headers=h)
            j = r.json()
            mail = j['email']
            
            with open(self.f, 'w') as w:
                w.write(mail)
            
            print(f"\n✅ Done!")
            print("-" * 25)
            print(f"📧 {mail}")
            print("-" * 25)
            
        except Exception as e:
            print("❗ Error!")
            print(f"Fix: {e}")
    
    def read(self):
        try:
            if not os.path.exists(self.f):
                print("❗ No mail. Make one first.")
                return
            
            with open(self.f, 'r') as r:
                mail = r.read().strip()
            
            print(f"\n📬 Checking: {mail}")
            print("-" * 30)
            
            url = f'https://api.internal.temp-mail.io/api/v3/email/{mail}/messages'
            r = requests.get(url)
            msgs = r.json()
            
            if msgs:
                print(f"📨 Got {len(msgs)} msg(s):")
                print("-" * 30)
                for i, m in enumerate(msgs, 1):
                    print(f"\n📧 #{i}:")
                    print(f"Title: {m['subject']}")
                    print(f"Text: {m['body_text']}")
                    print("-" * 20)
            else:
                print("📭 Empty.")
                
        except Exception as e:
            print("❗ Read error!")
            print(f"Fix: {e}")
    
    def kill(self):
        try:
            if os.path.exists(self.f):
                os.remove(self.f)
                print("\n✅ Gone!")
            else:
                print("❗ Nothing to kill.")
        except Exception as e:
            print("❗ Kill error!")
            print(f"Fix: {e}")
    
    def info(self):
        global n
        n += 1
        t = datetime.datetime.now()
        
        print("\n" + "="*25)
        print("       Info")
        print("="*25)
        print(f"ID: {n}")
        print(f"Time: {t}")
        
        if os.path.exists(self.f):
            with open(self.f, 'r') as r:
                mail = r.read().strip()
            print(f"Mail: {mail}")
        else:
            print("Mail: None")
        
        print("="*25)
    
    def go(self):
        print("Hi! Welcome to MailBox!")
        
        while True:
            self.menu()
            
            try:
                pick = input("\nPick (1-5): ").strip()
                
                if pick == '1':
                    self.new()
                elif pick == '2':
                    self.read()
                elif pick == '3':
                    self.kill()
                elif pick == '4':
                    self.info()
                elif pick == '5':
                    print("\nBye! 👋")
                    break
                else:
                    print("❗ Bad pick. Try 1-5.")
                
                input("\nPress Enter...")
                
            except KeyboardInterrupt:
                print("\n\nStopped. Bye! 👋")
                break
            except Exception as e:
                print(f"❗ Oops: {e}")

if __name__ == "__main__":
    box = Box()
    box.go()