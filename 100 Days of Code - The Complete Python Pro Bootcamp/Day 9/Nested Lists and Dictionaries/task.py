capitals = {
    "France": "Paris",
    "Germany": "Berlin",
}

#Nested list in dictionary

# travel_log = {
#     "France": ["Paris", "Lille", "Djon"],
#     "Germany": ["Stutgart", "Berlin",],
# }

#print(travel_log["France"][1])

nested_list = ["A", "B", ["C", "D"]]

print(nested_list[2][1])

travel_log = {
    "France": {
        "num_times_visited": 8,
        "cities_visited" : ["Paris", "Lille", "Djon"],
    },
    "Germany": {
        "num_times_visited": 5,
        "cities_visited": ["Hamburg","Stuttgart", "Berlin",],
    },
}

print(travel_log["Germany"]["cities_visited"][1])