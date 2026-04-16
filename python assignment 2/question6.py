def search_country(countries,target):
    for i in range(len(countries)):
        if countries[i] == target:
            return i
    return "Not found in list"
country_list = ['Nepal', 'India', 'china','USA']
print("Index:", search_country(country_list,"India"))
print("Index:", search_country(country_list,"France"))