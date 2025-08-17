# import json

# backeddata ={}
# backeddata = json.load(open("userdata.txt"))

# print(type(backeddata))
# print(next(iter(backeddata)))
# print(type(0))
# retrievedprojects ={}
# with open ("projectsdata.txt") as myfile:
#     allProjects = json.load(myfile)
# print(retrievedprojects)
# for i in allProjects:
#     print(f"developer email: {i} \nproject title: {allProjects[i][0]}")

# with open("projectsdata.txt") as file3:
#             projecttosearch = json.load(file3)
#             values = list(projecttosearch.values())
# qu = input("enter a start date to search with (in this format: dd-mm-yyyy)")
# n = -1
# for i in values:
#     n+=1
#     if i[3] == qu:
#             print(f"\ndeveloper email: {list(projecttosearch)[n]} \nproject title: {i[0]} \nproject description: {i[1]} \nFund targe: {i[2]} \nstart date: {i[3]} \nend date: {i[4]} \n -------------------------------")
            
            