def split_cookies(total, people):
    
    if not people:
        return 0, total
    else:
        cookies_each = total // people
        cookies_left = total % people
    
    return cookies_each, cookies_left
    
answer = split_cookies(100, 20)
print(answer)