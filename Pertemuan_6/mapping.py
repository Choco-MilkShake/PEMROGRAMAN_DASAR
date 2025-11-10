map = {'a' : 1, 'b' : 2}

set_items = map.items()
list_items = list(set_items)
print(list_items)
jumlah_element = len(set_items)
i = 0
while i < jumlah_element:
    key, value = list_items[i]
    print(f'key : {key}, Value : {value}')
    i+=1