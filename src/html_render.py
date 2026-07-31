with open('../data/comments_data.json', 'r',encoding='utf8') as f:
    data = f.read()
jsfile = 'var data = ' + data
with open('../html/data.js', 'w', encoding='utf8') as f:
    f.write(jsfile)



with open('../data/comments_data1.json', 'r',encoding='utf8') as f:
    data1 = f.read()
jsfile1 = 'var data1 = ' + data1
with open('../html/data1.js', 'w', encoding='utf8') as f:
    f.write(jsfile1)