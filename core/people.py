class People:
    def __init__(self, name:str,surname:str,years:int,middle_name:str=None,works:list[object]=None) -> None:
        self.name:str= name
        self.surname:str= surname
        self.years:int= years
        self.middle_name:str= middle_name 
        self.works:list = works

    def info(self):
        return f"{self.name} {self.surname} {"не работает" if self.works is None else ", ".join(map(lambda o: o.title, self.works))}"

    def __str__(self):
        return self.info()