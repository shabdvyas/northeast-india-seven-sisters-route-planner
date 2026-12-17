"""Seven Sisters route planner."""
STATES=[("Assam","Guwahati",3,"Kaziranga + Kamakhya"),("Meghalaya","Shillong",3,"Cherrapunji, Dawki"),
("Arunachal Pradesh","Itanagar/Tawang",4,"ILP required"),("Nagaland","Kohima",2,"ILP required"),
("Manipur","Imphal",2,"Loktak Lake"),("Mizoram","Aizawl",2,"ILP required"),
("Tripura","Agartala",2,"Ujjayanta Palace")]
DRIVES={("Guwahati","Shillong"):3,("Shillong","Cherrapunji"):2,("Guwahati","Kohima"):8,
("Kohima","Imphal"):6,("Guwahati","Agartala"):12}
def main():
    total_days=sum(s[2] for s in STATES)
    print("Seven Sisters grand circuit (start Guwahati):")
    for state,hub,days,note in STATES:
        print(f"  {state:<20} hub {hub:<16} {days} days - {note}")
    print(f"\nTotal suggested: {total_days} days (excluding long transfers)")
    print("\nKey drives:")
    for (a,b),h in DRIVES.items(): print(f"  {a} -> {b}: ~{h}h")
    print("\nApply for Inner Line Permits online before travel where noted.")
    print("Best season: October to April; monsoon landslides disrupt hill roads.")
if __name__=="__main__": main()
