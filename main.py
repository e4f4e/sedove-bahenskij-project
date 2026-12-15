from core.people import People
from core.works.works import Works

ing_game = Works(title="ing_game",workers={"Programmer":[200_000,3],"Game_designer":[200_000,5],"Creative":[100_000,3]})

sphere_success = Works(title="Сфера успеха",workers={"Бухгалтер":[61_000,1],"Курьер":[22_000,1],"методист":[50_000,9],"Product Manager":[123_218,1]})

maks = People(name="Мксим",balans="17 000",surname="Cедов-Бахениский",years=15)
maks.job(worker="Programmer",works=ing_game)

ing_game.pay_salaries()

print(sphere_success)
print(maks.balans)