# Match case statement (switch) = an alterative to using many 'elif' statement
#                                 execute some code if a value matches a 'case'
#                                 Benefits:cleaner and syntax is more readable
# def is_a_day(day):
#     match day:
#         case 1:
#             return "monday"
#         case 2:
#             return "tuesday"                             
#         case 3:
#             return "wednesday"                             
#         case 4:
#             return "thursday"                             
#         case 5:
#             return "friday"                             
#         case 6:
#             return "saturday"                             
#         case 7:
#             return "sunday"                             
#         case _:
#             return f"{day} invalid day"
# print(is_a_day(9)) 
#Exercise no: 02
def working_day(day):
    match day:
        case "sunday" | "saturday":
            return "its holiday"
        case "monday" |"tuesday" |"wednesday" |"thursday" |"friday":
            return "its a workig day"                                                         
        case _:
            return f"{day} invalid day"
print(working_day("sunday"))                            