#works.py

from core.works.worker import *



class Job():
    def __init__(self,title:str,age:int|str,user:object,salary:int|str=200_000) -> None:
        self.age:int|str = int(age)
        self.salary:int|str = float(str(salary).replace(" ",""))
        self.title = title
        self.user:str = user
        self.name:str = self.user.name


class Works():
    def __init__(self,title:str,workers:dict[str:list[int,int]],manae:int| str = 0 ) -> None:
        """класс работы"""
        self.title:str= title
        self.__workers:dict[str:list[int,int]]= workers
        self.worker:list= []
        self.manae:int|str = float(str(manae).replace(" ",""))


    def get_job(self,worker:str,user:object) -> int|str:
        """устраевает на работу человека"""
        try:
            for i in self.__workers:
                if worker == i and self.__workers[worker][1] > len(self.worker):
                    clss = Job
                    clss = clss(title=self.title,age=0,salary=self.__workers[worker][0],user=user)
                    self.worker.append(clss)
                    return clss
                
            return 0
        except Exception as e:
            return e


    def pay_salaries(self,job:str="all") -> None:
        """платит рабочим зарплату"""
        if job == "all":
            for i in self.worker:
                i.user.balans += i.salary


    def info(self) -> str:
        return f'Компания "{self.title}" в ней {len(self.worker)} человек их средняя зарплата {(sum([i[0] for k,i in self.__workers.items()])/len(self.__workers))}'


    def __str__(self) -> str:
        return self.info()
