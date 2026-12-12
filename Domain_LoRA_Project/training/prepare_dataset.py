
import json
import random
import os

# Computer Fundamentals knowledge base
knowledge = {
    "Computer": {
        "definition": "A computer is an electronic device that receives data, processes it, stores it, and produces information.",
        "purpose": "A computer is used to process data, perform calculations, store information, and help users complete tasks.",
        "example": "A desktop computer can be used to write documents, browse the internet, and analyze data.",
        "benefit": "Computers can process large amounts of data quickly and perform repetitive tasks accurately.",
        "limitation": "A computer depends on hardware and software, and it cannot independently understand every real-world situation."
    },
    "CPU": {
        "definition": "CPU stands for Central Processing Unit. It is the main processor that executes program instructions.",
        "purpose": "The CPU processes instructions, performs calculations, and controls operations inside a computer.",
        "example": "When a user opens a program, the CPU executes the instructions required to run it.",
        "benefit": "A faster CPU can execute instructions more quickly and improve system performance.",
        "limitation": "CPU performance can be limited by its processing capacity, heat, and power consumption."
    },
    "RAM": {
        "definition": "RAM stands for Random Access Memory. It is temporary memory used to hold data and programs currently in use.",
        "purpose": "RAM provides fast access to data that the CPU needs while programs are running.",
        "example": "When a user opens a web browser, its active data is loaded into RAM.",
        "benefit": "More RAM allows a computer to handle more active applications and tasks at the same time.",
        "limitation": "RAM is volatile memory, so its contents are lost when the computer is powered off."
    },
    "ROM": {
        "definition": "ROM stands for Read Only Memory. It is non-volatile memory that stores instructions and data.",
        "purpose": "ROM stores important instructions that a computer may need when starting up.",
        "example": "Firmware used to initialize computer hardware can be stored in non-volatile memory.",
        "benefit": "ROM retains its stored information even when electrical power is removed.",
        "limitation": "Traditional ROM cannot be easily modified after manufacturing."
    },
    "Operating System": {
        "definition": "An operating system is system software that manages computer hardware and software resources.",
        "purpose": "An operating system manages processes, memory, files, devices, and provides services for applications.",
        "example": "Microsoft Windows and Linux are examples of operating systems.",
        "benefit": "An operating system provides a convenient environment for users to interact with computer hardware and applications.",
        "limitation": "An operating system requires system resources and may contain security vulnerabilities."
    },
    "Database": {
        "definition": "A database is an organized collection of data that can be stored, accessed, managed, and updated.",
        "purpose": "A database helps applications store information and retrieve or update it efficiently.",
        "example": "A university database can store student names, identification numbers, and grades.",
        "benefit": "Databases support organized data management and efficient information retrieval.",
        "limitation": "Databases require proper design, maintenance, and security to protect stored information."
    },
    "Python": {
        "definition": "Python is a high-level, general-purpose programming language known for its readable syntax.",
        "purpose": "Python is used to develop applications, automate tasks, analyze data, and build machine learning systems.",
        "example": "A Python program can read a file, calculate the average of numbers, and display the result.",
        "benefit": "Python has a simple syntax and a large ecosystem of libraries.",
        "limitation": "Python can execute some computational tasks more slowly than compiled languages such as C."
    },
    "Hard Disk": {
        "definition": "A hard disk drive is a non-volatile storage device that stores digital data on magnetic disks.",
        "purpose": "A hard disk provides long-term storage for operating systems, applications, and user files.",
        "example": "A computer can use a hard disk to store documents, photos, and installed programs.",
        "benefit": "Hard disk drives generally provide large storage capacities at a relatively low cost.",
        "limitation": "Hard disk drives contain moving mechanical parts and are generally slower than SSDs."
    },
    "SSD": {
        "definition": "An SSD, or Solid State Drive, is a non-volatile storage device that uses flash memory.",
        "purpose": "An SSD stores operating systems, applications, and files for long-term access.",
        "example": "A laptop may use an SSD to load its operating system and applications quickly.",
        "benefit": "SSDs provide fast data access and have no moving mechanical parts.",
        "limitation": "SSDs usually cost more per unit of storage capacity than traditional hard disk drives."
    },
    "Input Devices": {
        "definition": "Input devices are hardware components used to enter data and instructions into a computer.",
        "purpose": "Input devices allow users to provide information and commands to computer systems.",
        "example": "A keyboard is used to enter text, while a mouse is used to control a pointer.",
        "benefit": "Input devices make it possible for users to interact with computer systems.",
        "limitation": "Input devices may require physical interaction and can be affected by hardware failures."
    },
    "Output Devices": {
        "definition": "Output devices are hardware components that present processed information to users.",
        "purpose": "Output devices communicate the results of computer processing through visual, printed, or audio output.",
        "example": "A monitor displays information, while a printer produces paper documents.",
        "benefit": "Output devices allow users to view, hear, or receive the results of computer operations.",
        "limitation": "Output devices may have limited resolution, speed, or output quality."
    },
    "Computer Network": {
        "definition": "A computer network is a group of connected devices that communicate and share resources.",
        "purpose": "Networks allow devices to exchange data and share resources such as files and printers.",
        "example": "Computers connected to the same office network can share files and access a shared printer.",
        "benefit": "Networks support communication, collaboration, and resource sharing.",
        "limitation": "Networks can face security threats, connection failures, and performance problems."
    },
    "LAN": {
        "definition": "LAN stands for Local Area Network. It connects devices within a limited geographical area.",
        "purpose": "A LAN allows devices in places such as homes, schools, and offices to communicate and share resources.",
        "example": "A school computer laboratory may connect all its computers through a LAN.",
        "benefit": "A LAN can provide fast communication and convenient resource sharing within a local area.",
        "limitation": "A LAN normally covers a limited geographical area and requires network administration."
    },
    "IP Address": {
        "definition": "An IP address is a numerical address used to identify a device on an IP network.",
        "purpose": "An IP address helps network devices identify communication endpoints and route data.",
        "example": "A device on a local network may have an IPv4 address such as 192.168.1.10.",
        "benefit": "IP addressing allows devices to communicate across interconnected networks.",
        "limitation": "Incorrect IP configuration can prevent a device from communicating with other network devices."
    },
    "Web Browser": {
        "definition": "A web browser is an application used to access and display web pages and other web content.",
        "purpose": "A browser sends requests to web servers and displays the returned web content to users.",
        "example": "Google Chrome and Mozilla Firefox are examples of web browsers.",
        "benefit": "Web browsers provide access to websites, online services, and web applications.",
        "limitation": "Browsers may expose users to malicious websites, tracking, and unsafe downloads."
    },
    "Compiler": {
        "definition": "A compiler is a software tool that translates source code into another form, often machine code.",
        "purpose": "A compiler translates a program so that it can be executed by a target system.",
        "example": "A C compiler translates C source code into executable machine code for a target platform.",
        "benefit": "Compiled programs can execute efficiently after the translation process.",
        "limitation": "Compilation may take time, and errors in source code must be corrected before successful compilation."
    },
    "Algorithm": {
        "definition": "An algorithm is a finite sequence of well-defined steps used to solve a problem.",
        "purpose": "An algorithm describes a systematic method for transforming input into a desired output.",
        "example": "A sorting algorithm arranges a list of numbers in ascending or descending order.",
        "benefit": "Algorithms provide structured solutions that can be analyzed and implemented in programs.",
        "limitation": "An inefficient algorithm may require excessive execution time or memory for large inputs."
    },
    "File System": {
        "definition": "A file system is a method used by an operating system to organize and manage files on storage devices.",
        "purpose": "A file system manages file names, directories, storage locations, and access to stored data.",
        "example": "NTFS is a file system commonly used by Microsoft Windows.",
        "benefit": "A file system helps users and applications organize and retrieve stored information.",
        "limitation": "File system corruption or incompatible formats can make stored files difficult to access."
    },
    "Cache Memory": {
        "definition": "Cache memory is a small and fast memory that stores copies of frequently accessed data.",
        "purpose": "Cache memory reduces the time needed to access data by keeping frequently used information close to the processor.",
        "example": "A CPU cache may store recently used instructions and data to reduce access delays.",
        "benefit": "Cache memory can improve processing performance by reducing average memory access time.",
        "limitation": "Cache memory has limited capacity and is more expensive per unit of storage than main memory."
    },
    "Cybersecurity": {
        "definition": "Cybersecurity is the practice of protecting computer systems, networks, and data from digital threats.",
        "purpose": "Cybersecurity aims to protect information and systems against unauthorized access, damage, and disruption.",
        "example": "Using strong passwords and multi-factor authentication helps protect online accounts.",
        "benefit": "Cybersecurity reduces risks to data confidentiality, integrity, and availability.",
        "limitation": "No security system can guarantee complete protection against every possible threat."
    }
}

# Different instruction styles
instruction_styles = [
    "{question}",
    "Please answer the following question: {question}",
    "Explain this clearly: {question}",
    "Give a beginner-friendly answer to this question: {question}",
    "Provide a concise explanation. {question}",
    "I am studying computer fundamentals. {question}",
    "Help me understand this concept: {question}",
    "Write a simple and accurate answer: {question}",
    "Can you explain the following? {question}",
    "Give me a clear educational answer: {question}"
]

question_types = {
    "definition": "What is {topic}?",
    "purpose": "What is the main purpose of {topic}?",
    "example": "Give an example of {topic}.",
    "benefit": "What is one important benefit of {topic}?",
    "limitation": "What is one limitation of {topic}?"
}

# Create 100 distinct question-answer pairs
base_examples = []

for topic, facts in knowledge.items():
    for fact_type, question_template in question_types.items():
        base_examples.append({
            "question": question_template.format(topic=topic),
            "response": facts[fact_type]
        })

# Shuffle and split BEFORE creating paraphrases
random.seed(42)
random.shuffle(base_examples)

train_base = base_examples[:80]
validation_base = base_examples[80:]


def create_examples(base_data):
    examples = []

    for item in base_data:
        for style in instruction_styles:
            examples.append({
                "instruction": style.format(question=item["question"]),
                "response": item["response"]
            })

    return examples


train_data = create_examples(train_base)
validation_data = create_examples(validation_base)

# Shuffle each set
random.shuffle(train_data)
random.shuffle(validation_data)

# Save files
os.makedirs("dataset", exist_ok=True)

with open("dataset/train.json", "w", encoding="utf-8") as file:
    json.dump(train_data, file, indent=4, ensure_ascii=False)

with open("dataset/validation.json", "w", encoding="utf-8") as file:
    json.dump(validation_data, file, indent=4, ensure_ascii=False)

print("Dataset preparation completed!")
print("Training examples:", len(train_data))
print("Validation examples:", len(validation_data))
print("Total examples:", len(train_data) + len(validation_data))
