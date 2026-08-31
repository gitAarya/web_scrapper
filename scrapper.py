import requests
import csv
from bs4 import BeautifulSoup
def fetch_url():
    url="https://realpython.github.io/fake-jobs/"
    res=requests.get(url)
    res.raise_for_status()
    return res.text

def export_csv(data):

    with open("jobs_data.csv","w",newline="",encoding="utf-8") as file:
        writer=csv.writer(file)
        writer.writerow(["Title","Company","Location","LearnURL","ApplyURL"])
        writer.writerows(data)

def get_text(element,selector):
    found=element.select_one(selector)
    return found.get_text(strip=True) if found else "N|A"
def get_link(element,index):
    links=element.find_all("a")
    return links[index].get("href") if len(links) else "N|A"
def main():
    try:
        html=fetch_url()
        # print(html)
        soup=BeautifulSoup(html,"html.parser")
        jobs=soup.find_all("div",class_="card-content")
        data=[]
        # print(type(jobs))
        for job in jobs:
            title=get_text(job,"h2.title")
            company=get_text(job,"h3.company")
            location=get_text(job,"p.location")
            learn_url=get_link(job,0)
            apply_url=get_link(job,1)

            data.append([
                title,
                company,
                location,
                learn_url,
                apply_url,
            ])
        export_csv(data)
        print("data expoted succcessfully! ")
    except Exception as e:
        print(str(e))
    
if __name__ =="__main__":
    main()