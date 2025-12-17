from pyscript import document, display

# Club information dictionary
clubs = {
    "CommArts": {
        "name": "Comm Arts Club",
        "description": "A club for students interested in communication and arts, focusing on media production, journalism, and creative expression.",
        "meeting_time": "Every Wednesday & Friday, 3:00-4:00 PM",
        "location": "Room 406",
        "moderator": "Ms. Yanis Fernandez",
        "members": 28,
        "category": "Academic",
        "activities": "Journalism, Creative Writing, Public Speaking, Media Production"
    },
    "SocSci": {
        "name": "SocSci Club",
        "description": "A club for students interested in debate, social problems, and politics.",
        "meeting_time": "Every Tuesday & Thursday, 3:00-4:00 PM",
        "location": "Room 409",
        "moderator": "Mr. Roberto Lim",
        "members": 28,
        "category": "Academic",
        "activities": "Debates, Model UN, Current Events Discussion, Social Advocacy"
    },
    "Science": {
        "name": "Science Club",
        "description": "A club for students interested in scientific concepts and science competitions.",
        "meeting_time": "Tuesdays (3:00-4:00 PM), Fridays (2:00-3:00 PM)",
        "location": "Science Laboratory",
        "moderator": "Ms. Maria Santos",
        "members": 35,
        "category": "Academic",
        "activities": "Experiments, Science Fairs, Quiz Bees, Research Projects"
    },
    "Math": {
        "name": "Math Club",
        "description": "A club for students interested in math and joining math competitions.",
        "meeting_time": "Mondays 2:30-4:30 PM",
        "location": "Room 305",
        "moderator": "Mr. Gabuya",
        "members": 30,
        "category": "Academic",
        "activities": "Math Olympiad Training, Problem Solving, Math Games"
    },
    "Band": {
        "name": "Band Club",
        "description": "A club for students interested in musical instruments and performing in school events.",
        "meeting_time": "Every Monday, Wednesday & Friday, 4:00-5:30 PM",
        "location": "Music Room",
        "moderator": "Mr. Emillio Alumno",
        "members": 42,
        "category": "Non-Academic",
        "activities": "Band Practice, School Performances, Music Competitions"
    },
    "Dance": {
        "name": "Dance Club",
        "description": "A club for students interested in dancing and joining dance competitions.",
        "meeting_time": "Every Tuesday & Thursday, 4:00-5:30 PM",
        "location": "5th Floor",
        "moderator": "Mr. Cases",
        "members": 38,
        "category": "Non-Academic",
        "activities": "Dance Training, Choreography, Dance Competitions, School Events"
    },
    "Glee": {
        "name": "Glee Club",
        "description": "A club for students interested in singing and performing in school events.",
        "meeting_time": "Every Wednesday & Friday, 4:00-5:00 PM",
        "location": "Music Room",
        "moderator": "Sir Denver Martin",
        "members": 33,
        "category": "Non-Academic",
        "activities": "Choir Practice, Solo/Group Performances, Music Festivals"
    }
}

def display_club_info(event):
    document.querySelector("#output").innerHTML = ""
    
    selected = document.querySelector("#clubSelect").value
    
    if not selected:
        return
    
    club = clubs[selected]
    
    profile = f"""˖ ִ𐙚  {club["name"]} ⋆.˚ ᡣ𐭩 

Category: {club["category"]}

Description: {club["description"]}

Meeting Time: {club["meeting_time"]}

Location: {club["location"]}

Moderator: {club["moderator"]}

Members: {club["members"]} students

Activities: {club["activities"]}

Are you interested? Contact the moderator or visit the club during meeting hours!
"""
    
    display(profile, target="output")