with open('data.js', 'r', encoding='utf-8-sig') as f:
    content = f.read()
with open('data.js', 'w', encoding='utf-8') as f:
    f.write(content)
print('Done')