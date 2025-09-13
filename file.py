#read mode
file_read = open('demo.txt', 'r')
print("File in Read Mode - ")
print(file_read.read())
file_read.close()

#write mode
file_write = open('demo.txt', 'w')
file_write.write("File in write mode...")
file_write.write("Hi how are you")
file_write.write("file in write mode 123455678")
file_write.close()

#append mode
file_append = open('demo.txt', 'a')
file_append.write("\n File in append mode")
file_append.write("Im taaha") #Scraped data of api responses are often saved in files for later analysis
file_append.close()



#program to count number of lines
file = open("demo.txt", "r")
content = file.read()
contentList = content.split("\n")
counter = 0
for i in contentList:
    if i:
        counter += 1

print("This is the number of lines in the file")
print(counter)