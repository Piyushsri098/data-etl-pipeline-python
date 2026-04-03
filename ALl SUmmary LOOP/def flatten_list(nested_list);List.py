def flatten_list(nested_list);
    result =[]
    for item in nested_list;
        if isinstance(item, list);
            result.extend(flatten_list(item))
            else;
            result.append(item)
            return result
        
        data = [1,[2,3],[4, [5,6]],7]
        print(flatten_list(data))
        #Output:[1,2,3,4,5,6,7]