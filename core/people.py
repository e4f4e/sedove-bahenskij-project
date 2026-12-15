#people.py

class People:
    def __init__(self, name:str,surname:str,years:int|str,balans:int|str=0,middle_name:str=None) -> None:
        """Класс человека"""
        self.name:str= name
        self.surname:str= surname
        self.years:int|str= int(years)
        self.middle_name:str= middle_name 
        self.works:list[object]|object= []
        self.balans:int|str = float(str(balans).replace(" ",""))

    def info(self) -> str:
        return f"{self.name} {self.surname} {"не работает" if [] == self.works else "работает в " + ", ".join(map(lambda o: "" if o is None else f"{o.title}", self.works))}"

    def job(self,worker:str,works:object) -> None:
        works = works.get_job(worker=worker,user=self)

        if works:
            self.works.append(works)
        else:
            print("Нет мест")


    def __str__(self) -> str:
        return self.info()