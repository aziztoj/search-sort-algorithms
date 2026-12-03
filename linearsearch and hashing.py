# # Comment
import time
import random

# functions
def linsearch(searchname):
    lincount = 0
    for index in range(len(originalnames)):
        if originalnames[index] == searchname:
            lincount += 1
            return "Found at position", index, lincount
        lincount += 1
    return "not found", lincount


def hashing(searchname):
    product = 1
    for letter in searchname:
        product = product * ord(letter)
    value = product / 1000
    value = value % 10
    return int(value) 


def hashsearch(searchname):
    hashcount = 0
    index = hashing(searchname)
    print(index)
    for i in hashtable[index]:
        if i == searchname:
            hashcount +=1
            return "Found", hashcount
        hashcount +=1
    return "Not Found", hashcount


def bubblesort(originalnames):
    for i in range(len(originalnames)):
        swapped = False
        for j in range(0,len(originalnames)-i-1):
            if originalnames[j] > originalnames[j+1]:
                originalnames[j],originalnames[j+1] = originalnames[j+1],originalnames[j]
                swapped = True
        if not swapped:
            break
    return originalnames


def binsearch(bubblesortednames,searchname):
    value = searchname
    found = False
    comparisons = 0
    low = 0
    high = len(bubblesortednames)-1
    while low <= high:
        mid = (low+high)//2
        comparisons +=1
        if bubblesortednames[mid] == value:
            found = True
            break
        elif bubblesortednames[mid] < value:
            low = mid+1
        else:
            high=mid-1
    if found:
        return "Found", comparisons
    else:
        return "Not Found", comparisons


def insertionsort(originalnames):
    pointer = 0      
    key = 1

    while key<len(originalnames):
        temp = originalnames[key]
        if temp < originalnames[pointer]:
                originalnames[key] = originalnames[pointer]
                pointer=pointer-1
        else:
            originalnames[pointer+1] = temp


def binarytree(originalnames):
    leftpointer = []
    rightpointer = []
    for x in range(len(originalnames)):
        leftpointer.append(-1)
        rightpointer.append(-1)

    for nextnum in range(1,len(originalnames)):
        current = 0
        while True:
                if originalnames[current] > originalnames[nextnum]:
                    if leftpointer[current] == -1:
                        leftpointer[current] = nextnum
                        break
                    else:
                        left = True
                        current = leftpointer[current]

                else:
                    if rightpointer[current] == -1:
                        rightpointer[current] = nextnum
                        break
                    else:
                        right = True
                        current = rightpointer[current]
                
                
            
    return leftpointer, rightpointer


def search(originalnames, searchname):
    left, right = binarytree(originalnames)
    found = False
    pointer = 0
    current = 0
    counter = 0
    treestart = time.perf_counter()  
    while found == False and pointer != -1:
        current = originalnames[pointer]
        if originalnames[pointer] == searchname:
            found = True
            break
        elif originalnames[pointer] > searchname:
            pointer = left[pointer]
        else:
            pointer = right[pointer]
        counter += 1
    treeend = time.perf_counter()  
    treetotal = treeend - treestart
    if found == True:
        print("name was found after", counter,"comparisons")
        print(f"{treetotal:.40f}")
    else:
        print("name was not found after", counter, "comparisons")


# main code
originalnames = [
    "Aiden", "Amelia", "Andrew", "Anna", "Anthony", "Aria", "Arthur", "Aubrey",
    "Benjamin", "Bella", "Brandon", "Brooklyn", "Caleb", "Camila", "Cameron", "Caroline",
    "Charles", "Charlotte", "Chase", "Chloe", "Christian", "Claire", "Christopher", "Clara",
    "Daniel", "Daisy", "David", "Delilah", "Dylan", "Eleanor", "Elijah", "Elizabeth",
    "Ella", "Ellie", "Emily", "Emma", "Ethan", "Eva", "Evelyn", "Ezra",
    "Faith", "Felix", "Fiona", "Finn", "Florence", "Gabriel", "Gabriella", "Gavin",
    "Gemma", "George", "Georgia", "Grace", "Grayson", "Hailey", "Hannah", "Harper",
    "Harrison", "Hazel", "Henry", "Hudson", "Hunter", "Isabella", "Isaac", "Isla",
    "Jack", "Jackson", "Jacob", "Jade", "James", "Jasmine", "Jason", "Jasper",
    "Jayden", "Jaxon", "Jennifer", "Jeremiah", "Jessica", "John", "Jonathan", "Joseph",
    "Josephine", "Joshua", "Josie", "Julia", "Julian", "Juliette", "Kai", "Katherine",
    "Kayla", "Kaylee", "Kennedy", "Kevin", "Kinsley", "Knox", "Landon", "Laura",
    "Lauren", "Layla", "Leah", "Leo", "Leon", "Leonardo", "Levi", "Liam",
    "Lillian", "Lily", "Lincoln", "Logan", "Lola", "Lucas", "Lucy", "Luke",
    "Luna", "Madeline", "Madison", "Mackenzie", "Maeve", "Maria", "Mariah", "Mark",
    "Mason", "Matthew", "Maya", "Megan", "Melanie", "Michael", "Michelle", "Mila",
    "Miles", "Molly", "Morgan", "Naomi", "Natalie", "Nathan", "Nathaniel", "Nora",
    "Noah", "Nolan", "Nora", "Oliver", "Olivia", "Owen", "Paisley", "Parker",
    "Penelope", "Peter", "Peyton", "Piper", "Preston", "Quinn", "Rachel", "Raelynn",
    "Reagan", "Rebecca", "Reese", "Remy", "Riley", "Robert", "Roman", "Ruby",
    "Ryan", "Sadie", "Samantha", "Samuel", "Sarah", "Savannah", "Scarlett", "Sebastian",
    "Serenity", "Sienna", "Simon", "Skylar", "Sofia", "Sophia", "Spencer", "Stella",
    "Stephen", "Steven", "Summer", "Sydney", "Taylor", "Theodore", "Thomas", "Tiffany",
    "Tristan", "Tyler", "Valentina", "Valerie", "Vanessa", "Violet", "Vivian", "Wesley",
    "William", "Willow", "Wyatt", "Xavier", "Yasmin", "Zachary", "Zoe", "Abigail",
    "Adalyn", "Adam", "Adeline", "Adrian", "Adriana", "Alana", "Alan", "Alayna",
    "Albert", "Alexa", "Alexander", "Alexandra", "Alexis", "Alice", "Alina", "Allison",
    "Allyson", "Amanda", "Amber", "Amira", "Amy", "Ana", "Andrea", "Angel",
    "Angela", "Angelina", "Annie", "April", "Ariana", "Arianna", "Ariel", "Ashley",
    "Asher", "Aspen", "Athena", "Audrey", "Aurora", "Austin", "Autumn", "Avery",
    "Bailey", "Barbara", "Beatrice", "Beau", "Beckett", "Becky", "Bianca", "Blake",
    "Blair", "Blaire", "Brady", "Braelyn", "Brayden", "Braylee", "Brent", "Brianna",
    "Brian", "Bridget", "Brielle", "Brody", "Brooke", "Bryan", "Bryce", "Brynn",
    "Caden", "Caitlin", "Calvin", "Carly", "Carson", "Carter", "Casey", "Cassidy",
    "Catherine", "Cecilia", "Celeste", "Cesar", "Chad", "Charlie", "Chelsea", "Cheryl",
    "Cindy", "Colby", "Cole", "Colin", "Connor", "Cooper", "Courtney", "Crystal",
    "Damian", "Damon", "Danielle", "Daphne", "Darren", "Dawn", "Dean", "Declan",
    "Dennis", "Derek", "Desiree", "Destiny", "Diego", "Dominic", "Dorian", "Dorothy",
    "Eddie", "Edgar", "Edith", "Edward", "Edwin", "Elaina", "Elaine", "Elena",
    "Eliana", "Elise", "Eliza", "Elizabeth", "Emerson", "Emilia", "Emmanuel", "Eric",
    "Erica", "Erik", "Erin", "Esme", "Esther", "Eugene", "Evan", "Everett",
    "Faith", "Felicia", "Fernando", "Finley", "Frances", "Francis", "Frank", "Gabriela",
    "Gage", "Garrett", "Giselle", "Gloria", "Grant", "Griffin", "Gwendolyn", "Haley",
    "Halle", "Harmony", "Harvey", "Hayden", "Heidi", "Helen", "Holden", "Hope",
    "Ian", "Imogen", "Irene", "Iris", "Isaiah", "Isabel", "Ivan", "Ivy",
    "Jackie", "Jacob", "Jalen", "Jameson", "Jamie", "Jared", "Javier", "Jayla",
    "Jenna", "Jeremy", "Jesse", "Jill", "Joanna", "Jocelyn", "Joel", "Jonah",
    "Jordan", "Jorge", "Joy", "Juan", "Judith", "Judy", "Justin", "Kaitlyn",
    "Kara", "Karen", "Karina", "Karla", "Kate", "Katelyn", "Kathleen", "Katie",
    "Kayden", "Keira", "Keith", "Kelly", "Kelsey", "Kendall", "Kerry", "Kimberly",
    "Kingston", "Kira", "Kristen", "Kristin", "Kyle", "Kylee", "Lacey", "Lana",
    "Laura", "Lauren", "Lawrence", "Leilani", "Lena", "Leslie", "Liam", "Lindsey",
    "Lisa", "Livia", "Lorenzo", "Louise", "Lucia", "Luis", "Lydia", "Mabel",
    "Mack", "Madelyn", "Magnolia", "Marcus", "Margaret", "Margot", "Mariana", "Marissa",
    "Martha", "Martin", "Mary", "Mason", "Matilda", "Max", "Maxwell", "Mckenzie",
    "Melody", "Melissa", "Mia", "Miguel", "Mikayla", "Miley", "Mina", "Miranda",
    "Miriam", "Molly", "Monica", "Mya", "Myra", "Nadia", "Nash", "Natalia",
    "Nate", "Neil", "Nicholas", "Nicole", "Nina", "Noelle", "Norman", "Nova",
    "Oscar", "Paige", "Paul", "Paula", "Payton", "Phoebe", "Poppy", "Priscilla",
    "Rafael", "Raquel", "Raven", "Raymond", "Rene", "Riley", "River", "Rochelle",
    "Rodney", "Roger", "Rosalie", "Rose", "Roselyn", "Rowan", "Roy", "Russell",
    "Sabrina", "Sage", "Salem", "Sally", "Samson", "Sandra", "Santiago", "Sasha",
    "Sawyer", "Scott", "Selena", "Serena", "Shane", "Shannon", "Shawn", "Shelby",
    "Shirley", "Sierra", "Silas", "Skye", "Sloane", "Sonia", "Sonya", "Stacy",
    "Stanley", "Summer", "Tara", "Tate", "Tessa", "Tess", "Tobias", "Tony",
    "Travis", "Trevor", "Trinity", "Troy", "Valeria", "Veronica", "Victoria", "Vincent",
    "Wade", "Walter", "Warren", "Waylon", "Wendy", "Weston", "Whitney", "Will",
    "Winona", "Xander", "Yara", "Yvette", "Zachariah", "Zara", "Zayden", "Zelda"
]



searchname = input("Enter a name to search: ")

#Linear Search
linsearchstart_time = time.perf_counter()
print(linsearch(searchname))
linsearchend_time = time.perf_counter()
linsearchtimetaken = linsearchend_time - linsearchstart_time
print(f"{linsearchtimetaken:.40f}")

#Creating Hashtable and Searching through it
hashtable = [[None] for _ in range(500)]
for i in originalnames:
    index = hashing(i)
    if hashtable[index][0] == None:
        hashtable[index][0] = i
    else:
        hashtable[index].append(i)

hashstart_time = time.perf_counter()
print(hashsearch(searchname))
hashend_time = time.perf_counter()
hashtotal = hashend_time - hashstart_time
print(f"{hashtotal:.40f}")  


#Bubble Sorting the names
bubblesortednames = bubblesort(originalnames)

#Binary Searching through the bubble sorted list
binstart = time.perf_counter()
print(binsearch(bubblesortednames,searchname))
binend = time.perf_counter()
bintotal = binend - binstart
print(f"{bintotal:.40f}")


#Shuffling the names list, Creating Binary Tree and Searching through it
random.shuffle(originalnames)
print("BINARY TREE SEARCH:")    
search(originalnames,searchname)
