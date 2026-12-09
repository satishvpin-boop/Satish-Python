
skill_dict = {"Language" : "Python Language",
              "Database" : "Snowflake Database",
              "Etl Tool" : "Informatica Etl tool"
              }

def nsr_skill_func(skill):

    if skill in skill_dict:
         print(f"The trending{skill} is : {skill_dict[skill]}")
    else:
         print("The skill  not found")
