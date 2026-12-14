"""AI Fitness Meal Macro Planner - macro targets + sample meals by goal."""
GOALS={"fat_loss":{"kcal_per_kg":26,"protein":2.2,"fat_pct":0.25},"muscle_gain":{"kcal_per_kg":38,"protein":2.0,"fat_pct":0.25},"maintain":{"kcal_per_kg":32,"protein":1.6,"fat_pct":0.28},"athletic":{"kcal_per_kg":42,"protein":1.8,"fat_pct":0.22}}
MEALS={
 "veg":[("Breakfast","Moong dal chilla + curd + peanuts",520,28),("Lunch","Rajma, brown rice, paneer sabzi, salad",780,38),("Snack","Whey/soy shake + banana",320,30),("Dinner","Tofu stir-fry, roti, dal",650,36)],
 "non-veg":[("Breakfast","Egg omelette (4 eggs) + oats + milk",560,36),("Lunch","Chicken curry, rice, dal, salad",820,52),("Snack","Greek yogurt + whey",300,34),("Dinner","Grilled fish/chicken, roti, sabzi",640,44)]}
def macros(weight_kg,goal):
    g=GOALS[goal]; kcal=round(weight_kg*g["kcal_per_kg"]); protein=round(weight_kg*g["protein"])
    fat=round(kcal*g["fat_pct"]/9); carbs=max(0,round((kcal-protein*4-fat*9)/4))
    return {"calories":kcal,"protein_g":protein,"carbs_g":carbs,"fat_g":fat}
def scale_plan(diet,target_kcal):
    meals=MEALS[diet]; total=sum(m[2] for m in meals); f=target_kcal/total
    return [(n,d,round(k*f),round(p*f)) for n,d,k,p in meals]
def main():
    print("=== AI Fitness Meal Macro Planner ===")
    for goal in GOALS:
        m=macros(70,goal); print(f"\n70 kg | {goal}: {m['calories']} kcal | P {m['protein_g']}g C {m['carbs_g']}g F {m['fat_g']}g")
    for diet in MEALS:
        print(f"\nSample {diet} day (muscle_gain, scaled):")
        for n,d,k,p in scale_plan(diet,macros(70,"muscle_gain")["calories"]):
            print(f"  {n:10s} {d} -> {k} kcal, {p}g protein")
    print("\nTip: hit protein first, adjust carbs to move weight up/down.")
if __name__=="__main__": main()
