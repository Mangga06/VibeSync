"""
Create a complete Excel dataset with:
- Image paths
- Mood/Emotion labels
- Genre categories
- Song recommendations
- All relevant fields
"""
import os
import pandas as pd
import random

# Emotions
EMOTIONS = ['angry', 'happy', 'sad', 'surprise', 'neutral', 'upset']

# Genres
GENRES = ['english', 'hindi', 'punjabi']

# Base paths
BASE_PATH = 'c:/Users/MANALI/OneDrive/Desktop/practical docs/6th Sem/DL/Project/DL_Project/dataset'
EXCEL_PATH = 'c:/Users/MANALI/OneDrive/Desktop/practical docs/6th Sem/DL/Project/DL_Project/complete_dataset.xlsx'

# Song database with mood, genre, and song details
SONGS_DATABASE = {
    'english': {
        'happy': [
            {'song_name': 'Happy', 'artist': 'Pharrell Williams', 'genre': 'Pop', 'mood': 'Happy', 'duration': '3:53', 'year': 2013},
            {'song_name': "Don't Stop Me Now", 'artist': 'Queen', 'genre': 'Rock', 'mood': 'Happy', 'duration': '3:29', 'year': 1978},
            {'song_name': 'Walking on Sunshine', 'artist': 'Katrina and The Waves', 'genre': 'Pop', 'mood': 'Happy', 'duration': '4:00', 'year': 1983},
            {'song_name': 'Uptown Funk', 'artist': 'Bruno Mars', 'genre': 'Funk', 'mood': 'Happy', 'duration': '4:30', 'year': 2014},
            {'song_name': 'Shake It Off', 'artist': 'Taylor Swift', 'genre': 'Pop', 'mood': 'Happy', 'duration': '3:39', 'year': 2014},
            {'song_name': "Can't Stop the Feeling", 'artist': 'Justin Timberlake', 'genre': 'Pop', 'mood': 'Happy', 'duration': '3:56', 'year': 2016},
            {'song_name': 'Roar', 'artist': 'Katy Perry', 'genre': 'Pop', 'mood': 'Happy', 'duration': '4:02', 'year': 2013},
            {'song_name': 'Good Vibrations', 'artist': 'The Beach Boys', 'genre': 'Rock', 'mood': 'Happy', 'duration': '3:57', 'year': 1966},
            {'song_name': 'I Gotta Feeling', 'artist': 'Black Eyed Peas', 'genre': 'Pop', 'mood': 'Happy', 'duration': '4:49', 'year': 2009},
            {'song_name': 'Dynamite', 'artist': 'BTS', 'genre': 'K-Pop', 'mood': 'Happy', 'duration': '3:52', 'year': 2010},
        ],
        'sad': [
            {'song_name': 'Someone Like You', 'artist': 'Adele', 'genre': 'Pop', 'mood': 'Sad', 'duration': '4:45', 'year': 2011},
            {'song_name': 'Tears in Heaven', 'artist': 'Eric Clapton', 'genre': 'Ballad', 'mood': 'Sad', 'duration': '4:36', 'year': 1992},
            {'song_name': 'My Heart Will Go On', 'artist': 'Celine Dion', 'genre': 'Pop', 'mood': 'Sad', 'duration': '4:40', 'year': 1997},
            {'song_name': 'Hurt', 'artist': 'Johnny Cash', 'genre': 'Country', 'mood': 'Sad', 'duration': '3:50', 'year': 2002},
            {'song_name': 'Nothing Compares 2 U', 'artist': 'Sinead O Connor', 'genre': 'Pop', 'mood': 'Sad', 'duration': '4:33', 'year': 1990},
            {'song_name': 'Hello', 'artist': 'Adele', 'genre': 'Pop', 'mood': 'Sad', 'duration': '5:09', 'year': 2015},
            {'song_name': 'All of Me', 'artist': 'John Legend', 'genre': 'R&B', 'mood': 'Sad', 'duration': '4:29', 'year': 2013},
            {'song_name': 'Skinny Love', 'artist': 'Birdy', 'genre': 'Indie', 'mood': 'Sad', 'duration': '3:59', 'year': 2013},
            {'song_name': 'The Night We Met', 'artist': 'Lord Huron', 'genre': 'Indie', 'mood': 'Sad', 'duration': '5:28', 'year': 2017},
            {'song_name': 'Fix You', 'artist': 'Coldplay', 'genre': 'Rock', 'mood': 'Sad', 'duration': '4:55', 'year': 2005},
        ],
        'angry': [
            {'song_name': 'Break Stuff', 'artist': 'Limp Bizkit', 'genre': 'Nu Metal', 'mood': 'Angry', 'duration': '2:47', 'year': 1999},
            {'song_name': 'Killing in the Name', 'artist': 'Rage Against the Machine', 'genre': 'Rap Metal', 'mood': 'Angry', 'duration': '5:45', 'year': 1992},
            {'song_name': 'Smells Like Teen Spirit', 'artist': 'Nirvana', 'genre': 'Grunge', 'mood': 'Angry', 'duration': '5:01', 'year': 1991},
            {'song_name': 'Enter Sandman', 'artist': 'Metallica', 'genre': 'Metal', 'mood': 'Angry', 'duration': '5:29', 'year': 1991},
            {'song_name': 'Bulls on Parade', 'artist': 'Rage Against the Machine', 'genre': 'Rap Metal', 'mood': 'Angry', 'duration': '3:50', 'year': 1996},
            {'song_name': 'Chop Suey', 'artist': 'System of a Down', 'genre': 'Nu Metal', 'mood': 'Angry', 'duration': '3:30', 'year': 2001},
            {'song_name': 'In the End', 'artist': 'Linkin Park', 'genre': 'Nu Metal', 'mood': 'Angry', 'duration': '3:36', 'year': 2000},
            {'song_name': 'Numb', 'artist': 'Linkin Park', 'genre': 'Nu Metal', 'mood': 'Angry', 'duration': '3:05', 'year': 2003},
            {'song_name': 'Break the Cycle', 'artist': 'Staind', 'genre': 'Alternative', 'mood': 'Angry', 'duration': '4:21', 'year': 2001},
            {'song_name': 'Given Up', 'artist': 'Linkin Park', 'genre': 'Nu Metal', 'mood': 'Angry', 'duration': '3:09', 'year': 2007},
        ],
        'surprise': [
            {'song_name': 'Pink Panther Theme', 'artist': 'Henry Mancini', 'genre': 'Jazz', 'mood': 'Surprise', 'duration': '2:42', 'year': 1963},
            {'song_name': 'Bad to the Bone', 'artist': 'George Thorogood', 'genre': 'Rock', 'mood': 'Surprise', 'duration': '4:50', 'year': 1982},
            {'song_name': 'Smooth Criminal', 'artist': 'Michael Jackson', 'genre': 'Pop', 'mood': 'Surprise', 'duration': '4:17', 'year': 1988},
            {'song_name': 'Wannabe', 'artist': 'Spice Girls', 'genre': 'Pop', 'mood': 'Surprise', 'duration': '2:56', 'year': 1996},
            {'song_name': 'Power', 'artist': 'Kanye West', 'genre': 'Hip Hop', 'mood': 'Surprise', 'duration': '4:52', 'year': 2010},
            {'song_name': 'Yeah!', 'artist': 'Usher', 'genre': 'R&B', 'mood': 'Surprise', 'duration': '4:10', 'year': 2004},
            {'song_name': 'Toxic', 'artist': 'Britney Spears', 'genre': 'Pop', 'mood': 'Surprise', 'duration': '3:19', 'year': 2003},
            {'song_name': 'Mr. Brightside', 'artist': 'The Killers', 'genre': 'Indie', 'mood': 'Surprise', 'duration': '3:42', 'year': 2003},
            {'song_name': 'Uptown Funk', 'artist': 'Bruno Mars', 'genre': 'Funk', 'mood': 'Surprise', 'duration': '4:30', 'year': 2014},
            {'song_name': 'Stronger', 'artist': 'Kanye West', 'genre': 'Hip Hop', 'mood': 'Surprise', 'duration': '5:12', 'year': 2007},
        ],
        'neutral': [
            {'song_name': 'River Flows in You', 'artist': 'Yiruma', 'genre': 'Piano', 'mood': 'Neutral', 'duration': '3:30', 'year': 2003},
            {'song_name': 'Clair de Lune', 'artist': 'Debussy', 'genre': 'Classical', 'mood': 'Neutral', 'duration': '5:00', 'year': 1905},
            {'song_name': 'Watermark', 'artist': 'Enya', 'genre': 'New Age', 'mood': 'Neutral', 'duration': '2:25', 'year': 1991},
            {'song_name': 'Someone Like You', 'artist': 'Adele', 'genre': 'Pop', 'mood': 'Neutral', 'duration': '4:45', 'year': 2011},
            {'song_name': 'Hallelujah', 'artist': 'Jeff Buckley', 'genre': 'Folk', 'mood': 'Neutral', 'duration': '6:56', 'year': 1994},
            {'song_name': 'Sunflower', 'artist': 'Post Malone', 'genre': 'Pop', 'mood': 'Neutral', 'duration': '2:38', 'year': 2018},
            {'song_name': 'Lovely', 'artist': 'Billie Eilish', 'genre': 'Pop', 'mood': 'Neutral', 'duration': '3:21', 'year': 2018},
            {'song_name': 'Breathe Easy', 'artist': 'James Bay', 'genre': 'Indie', 'mood': 'Neutral', 'duration': '4:02', 'year': 2014},
            {'song_name': 'Fast Car', 'artist': 'Tracy Chapman', 'genre': 'Folk', 'mood': 'Neutral', 'duration': '4:57', 'year': 1988},
            {'song_name': 'Use Somebody', 'artist': 'Kings of Leon', 'genre': 'Rock', 'mood': 'Neutral', 'duration': '3:50', 'year': 2008},
        ],
        'upset': [
            {'song_name': 'Creep', 'artist': 'Radiohead', 'genre': 'Alternative', 'mood': 'Upset', 'duration': '3:56', 'year': 1992},
            {'song_name': 'Everybody Hurts', 'artist': 'R.E.M.', 'genre': 'Alternative', 'mood': 'Upset', 'duration': '4:56', 'year': 1992},
            {'song_name': 'One', 'artist': 'U2', 'genre': 'Rock', 'mood': 'Upset', 'duration': '4:35', 'year': 1991},
            {'song_name': 'Heart of Gold', 'artist': 'Neil Young', 'genre': 'Folk', 'mood': 'Upset', 'duration': '3:07', 'year': 1972},
            {'song_name': 'Wonderwall', 'artist': 'Oasis', 'genre': 'Britpop', 'mood': 'Upset', 'duration': '4:18', 'year': 1995},
            {'song_name': 'No Surprises', 'artist': 'Radiohead', 'genre': 'Alternative', 'mood': 'Upset', 'duration': '3:51', 'year': 1997},
            {'song_name': 'Bitter Sweet Symphony', 'artist': 'The Verve', 'genre': 'Britpop', 'mood': 'Upset', 'duration': '5:57', 'year': 1997},
            {'song_name': 'Karma Police', 'artist': 'Radiohead', 'genre': 'Alternative', 'mood': 'Upset', 'duration': '4:24', 'year': 1997},
            {'song_name': 'The Scientist', 'artist': 'Coldplay', 'genre': 'Rock', 'mood': 'Upset', 'duration': '5:09', 'year': 2002},
            {'song_name': 'Say Something', 'artist': 'A Great Big World', 'genre': 'Indie', 'mood': 'Upset', 'duration': '3:33', 'year': 2013},
        ]
    },
    'hindi': {
        'happy': [
            {'song_name': 'Kar Gayi Chull', 'artist': 'Badshah', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '3:56', 'year': 2016},
            {'song_name': 'Nach Baliye', 'artist': 'Udit Narayan', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '4:12', 'year': 2000},
            {'song_name': 'Mundian To Bach Ke', 'artist': 'Panjabi MC', 'genre': 'Bhangra', 'mood': 'Happy', 'duration': '3:54', 'year': 1998},
            {'song_name': 'Chaiyya Chaiyya', 'artist': 'Sukhwinder Singh', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '6:14', 'year': 1998},
            {'song_name': 'Dil Chahta Hai', 'artist': 'Unknown', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '4:35', 'year': 2001},
            {'song_name': 'Senorita', 'artist': 'Vijay, Ileana', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '4:38', 'year': 2019},
            {'song_name': 'Taree Zameen Par', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '4:47', 'year': 2009},
            {'song_name': 'Ek Hasina Thi', 'artist': 'Saif Ali Khan', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '4:25', 'year': 2003},
            {'song_name': 'Disco Deewane', 'artist': 'Zahra', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '4:02', 'year': 2011},
            {'song_name': 'Jab We Met', 'artist': 'Geet', 'genre': 'Bollywood', 'mood': 'Happy', 'duration': '4:18', 'year': 2007},
        ],
        'sad': [
            {'song_name': 'Tere Bina', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '4:08', 'year': 2009},
            {'song_name': 'Chaiyya Chaiyya', 'artist': 'Sukhwinder Singh', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '6:14', 'year': 1998},
            {'song_name': 'Agar Tum Saath Ho', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '5:41', 'year': 2014},
            {'song_name': 'Tum Hi Ho', 'artist': 'Aashiqui 2', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '4:22', 'year': 2013},
            {'song_name': 'Raanjhanaa', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '4:55', 'year': 2013},
            {'song_name': 'Dil Se', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '5:23', 'year': 1998},
            {'song_name': 'Kabhi Kabhi', 'artist': 'R.D. Burman', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '4:56', 'year': 1976},
            {'song_name': 'Jodhaa Akbar', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '5:12', 'year': 2008},
            {'song_name': 'Lagaan', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '4:45', 'year': 2001},
            {'song_name': 'My Name is Khan', 'artist': 'Shankar-Ehsaan-Loy', 'genre': 'Bollywood', 'mood': 'Sad', 'duration': '4:38', 'year': 2010},
        ],
        'angry': [
            {'song_name': 'Mundian To Bach Ke', 'artist': 'Panjabi MC', 'genre': 'Bhangra', 'mood': 'Angry', 'duration': '3:54', 'year': 1998},
            {'song_name': 'Channa Mereya', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Angry', 'duration': '4:30', 'year': 2016},
            {'song_name': 'Jab Tak', 'artist': 'Armaan Malik', 'genre': 'Bollywood', 'mood': 'Angry', 'duration': '3:55', 'year': 2016},
            {'song_name': 'Bhaag Milkha Bhaag', 'artist': 'Shankar-Ehsaan-Loy', 'genre': 'Bollywood', 'mood': 'Angry', 'duration': '4:12', 'year': 2013},
            {'song_name': 'Dangal', 'artist': 'Pritam', 'genre': 'Bollywood', 'mood': 'Angry', 'duration': '4:25', 'year': 2016},
            {'song_name': 'Sultan', 'artist': 'Vishal-Shekhar', 'genre': 'Bollywood', 'mood': 'Angry', 'duration': '4:05', 'year': 2016},
            {'song_name': 'Ghazi', 'artist': 'Shankar-Ehsaan-Loy', 'genre': 'Bollywood', 'mood': 'Angry', 'duration': '4:45', 'year': 2017},
            {'song_name': 'Padmaavat', 'artist': 'Sanjoy Le Guin', 'genre': 'Bollywood', 'mood': 'Angry', 'duration': '4:18', 'year': 2018},
            {'song_name': 'Gully Boy', 'artist': 'Various', 'genre': 'Hip Hop', 'mood': 'Angry', 'duration': '3:58', 'year': 2019},
            {'song_name': 'War', 'artist': 'Vishal-Shekhar', 'genre': 'Bollywood', 'mood': 'Angry', 'duration': '3:45', 'year': 2019},
        ],
        'surprise': [
            {'song_name': 'Disco Deewane', 'artist': 'Zahra', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '4:02', 'year': 2011},
            {'song_name': 'Sheila Ki Jawani', 'artist': 'Katrina Kaif', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '3:42', 'year': 2010},
            {'song_name': 'Munni Badnaam Hui', 'artist': 'Vijay, Ashraf', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '3:35', 'year': 2010},
            {'song_name': 'Fevicol Se', 'artist': 'Baba Sehgal', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '3:52', 'year': 2013},
            {'song_name': 'Tandoori Nights', 'artist': 'Various', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '4:05', 'year': 2015},
            {'song_name': 'Dhating Nach', 'artist': 'Phataudi', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '3:48', 'year': 2014},
            {'song_name': 'Blue Eyes', 'artist': 'Yo Yo Honey Singh', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '3:50', 'year': 2013},
            {'song_name': 'Sunset Point', 'artist': 'Various', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '4:12', 'year': 2017},
            {'song_name': 'Total Dhamaal', 'artist': 'Various', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '3:55', 'year': 2019},
            {'song_name': 'Housefull 4', 'artist': 'Various', 'genre': 'Bollywood', 'mood': 'Surprise', 'duration': '4:02', 'year': 2019},
        ],
        'neutral': [
            {'song_name': 'Raanjhanaa', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:55', 'year': 2013},
            {'song_name': 'Dil Se', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '5:23', 'year': 1998},
            {'song_name': 'Lagaan', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:45', 'year': 2001},
            {'song_name': 'Kabhi Kabhi', 'artist': 'R.D. Burman', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:56', 'year': 1976},
            {'song_name': 'Omkara', 'artist': 'Vishal Bhardwaj', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:38', 'year': 2006},
            {'song_name': 'Dev.D', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:15', 'year': 2009},
            {'song_name': 'Rock On!!', 'artist': 'Shankar-Ehsaan-Loy', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:42', 'year': 2008},
            {'song_name': 'Bhaag Milkha Bhaag', 'artist': 'Shankar-Ehsaan-Loy', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:12', 'year': 2013},
            {'song_name': 'Tamasha', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:55', 'year': 2015},
            {'song_name': 'Ae Dil Hai Mushkil', 'artist': 'Pritam', 'genre': 'Bollywood', 'mood': 'Neutral', 'duration': '4:35', 'year': 2016},
        ],
        'upset': [
            {'song_name': 'Chaiyya Chaiyya', 'artist': 'Sukhwinder Singh', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '6:14', 'year': 1998},
            {'song_name': 'Tere Bina', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '4:08', 'year': 2009},
            {'song_name': 'Agar Tum Saath Ho', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '5:41', 'year': 2014},
            {'song_name': 'Tum Hi Ho', 'artist': 'Aashiqui 2', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '4:22', 'year': 2013},
            {'song_name': 'Kabhi Kabhi', 'artist': 'R.D. Burman', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '4:56', 'year': 1976},
            {'song_name': 'Dil Se', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '5:23', 'year': 1998},
            {'song_name': 'Raanjhanaa', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '4:55', 'year': 2013},
            {'song_name': 'Omkara', 'artist': 'Vishal Bhardwaj', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '4:38', 'year': 2006},
            {'song_name': 'Dev.D', 'artist': 'A.R. Rahman', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '4:15', 'year': 2009},
            {'song_name': 'Rock On!!', 'artist': 'Shankar-Ehsaan-Loy', 'genre': 'Bollywood', 'mood': 'Upset', 'duration': '4:42', 'year': 2008},
        ]
    },
    'punjabi': {
        'happy': [
            {'song_name': 'Kurta Pajama', 'artist': 'Kulwinder Dhillon', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '4:12', 'year': 2007},
            {'song_name': 'Nach Di Aal', 'artist': 'Kulwinder Dhillon', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '4:35', 'year': 2008},
            {'song_name': 'Ghungroo', 'artist': 'War', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '3:58', 'year': 2019},
            {'song_name': 'High Rated Gabru', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '3:21', 'year': 2017},
            {'song_name': 'Lahore', 'artist': 'Bhumika', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '3:35', 'year': 2018},
            {'song_name': 'Nazar', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '3:48', 'year': 2018},
            {'song_name': 'Suit Suit', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '3:10', 'year': 2016},
            {'song_name': 'Ishq My', 'artist': 'Kamal Heer', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '4:05', 'year': 2015},
            {'song_name': 'Aashiq Banaya', 'artist': 'Neha Kakkar', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '3:22', 'year': 2018},
            {'song_name': 'Tere Bin', 'artist': 'Simmba', 'genre': 'Punjabi', 'mood': 'Happy', 'duration': '3:45', 'year': 2018},
        ],
        'sad': [
            {'song_name': 'Raat Di Gedi', 'artist': 'Jasbir Jassi', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '4:18', 'year': 2010},
            {'song_name': 'Sham', 'artist': 'Amrinder Gill', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '4:05', 'year': 2012},
            {'song_name': 'Nazar', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '3:48', 'year': 2018},
            {'song_name': 'Akhri Raasta', 'artist': 'Jasbir Jassi', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '4:25', 'year': 2011},
            {'song_name': 'Dulhan', 'artist': 'Harbhajan Mann', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '4:32', 'year': 2009},
            {'song_name': 'Musafir', 'artist': 'Atif Aslam', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '4:15', 'year': 2014},
            {'song_name': 'Tere Bin', 'artist': 'Simmba', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '3:45', 'year': 2018},
            {'song_name': 'Jhond', 'artist': 'Kulwinder Dhillon', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '4:08', 'year': 2010},
            {'song_name': 'Pehle Bhi Main', 'artist': 'Jasbir Jassi', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '4:22', 'year': 2013},
            {'song_name': 'Mitti Di Khushboo', 'artist': 'A. Kay', 'genre': 'Punjabi', 'mood': 'Sad', 'duration': '4:35', 'year': 2014},
        ],
        'angry': [
            {'song_name': 'Warning', 'artist': 'Shubh', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:45', 'year': 2022},
            {'song_name': 'Baller', 'artist': 'Shubh', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:32', 'year': 2022},
            {'song_name': 'Makhna', 'artist': 'Drive', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:58', 'year': 2019},
            {'song_name': 'Power', 'artist': 'Parmex', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:22', 'year': 2021},
            {'song_name': 'Boss', 'artist': 'Karan Aujla', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:48', 'year': 2020},
            {'song_name': 'Chauffeur', 'artist': 'Diljit Dosanjh', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:55', 'year': 2019},
            {'song_name': 'Dollar', 'artist': 'Karan Aujla', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:42', 'year': 2020},
            {'song_name': 'Don't Look', 'artist': 'Karan Aujla', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:28', 'year': 2020},
            {'song_name': 'No Love', 'artist': 'Shubh', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '3:15', 'year': 2022},
            {'song_name': 'Premika', 'artist': 'Diljit Dosanjh', 'genre': 'Punjabi', 'mood': 'Angry', 'duration': '4:05', 'year': 2015},
        ],
        'surprise': [
            {'song_name': 'Kurta Pajama', 'artist': 'Kulwinder Dhillon', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '4:12', 'year': 2007},
            {'song_name': 'Nach Di Aal', 'artist': 'Kulwinder Dhillon', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '4:35', 'year': 2008},
            {'song_name': 'Ghungroo', 'artist': 'War', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '3:58', 'year': 2019},
            {'song_name': 'High Rated Gabru', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '3:21', 'year': 2017},
            {'song_name': 'Lahore', 'artist': 'Bhumika', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '3:35', 'year': 2018},
            {'song_name': 'Nazar', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '3:48', 'year': 2018},
            {'song_name': 'Suit Suit', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '3:10', 'year': 2016},
            {'song_name': 'Ishq My', 'artist': 'Kamal Heer', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '4:05', 'year': 2015},
            {'song_name': 'Aashiq Banaya', 'artist': 'Neha Kakkar', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '3:22', 'year': 2018},
            {'song_name': 'Tere Bin', 'artist': 'Simmba', 'genre': 'Punjabi', 'mood': 'Surprise', 'duration': '3:45', 'year': 2018},
        ],
        'neutral': [
            {'song_name': 'Raat Di Gedi', 'artist': 'Jasbir Jassi', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '4:18', 'year': 2010},
            {'song_name': 'Sham', 'artist': 'Amrinder Gill', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '4:05', 'year': 2012},
            {'song_name': 'Lahore', 'artist': 'Bhumika', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '3:35', 'year': 2018},
            {'song_name': 'Nazar', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '3:48', 'year': 2018},
            {'song_name': 'Suit Suit', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '3:10', 'year': 2016},
            {'song_name': 'Ishq My', 'artist': 'Kamal Heer', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '4:05', 'year': 2015},
            {'song_name': 'Mitti Di Khushboo', 'artist': 'A. Kay', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '4:35', 'year': 2014},
            {'song_name': 'Jhond', 'artist': 'Kulwinder Dhillon', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '4:08', 'year': 2010},
            {'song_name': 'Dulhan', 'artist': 'Harbhajan Mann', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '4:32', 'year': 2009},
            {'song_name': 'Musafir', 'artist': 'Atif Aslam', 'genre': 'Punjabi', 'mood': 'Neutral', 'duration': '4:15', 'year': 2014},
        ],
        'upset': [
            {'song_name': 'Akhri Raasta', 'artist': 'Jasbir Jassi', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '4:25', 'year': 2011},
            {'song_name': 'Dulhan', 'artist': 'Harbhajan Mann', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '4:32', 'year': 2009},
            {'song_name': 'Musafir', 'artist': 'Atif Aslam', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '4:15', 'year': 2014},
            {'song_name': 'Tere Bin', 'artist': 'Simmba', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '3:45', 'year': 2018},
            {'song_name': 'Raat Di Gedi', 'artist': 'Jasbir Jassi', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '4:18', 'year': 2010},
            {'song_name': 'Sham', 'artist': 'Amrinder Gill', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '4:05', 'year': 2012},
            {'song_name': 'Nazar', 'artist': 'Guru Randhawa', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '3:48', 'year': 2018},
            {'song_name': 'Pehle Bhi Main', 'artist': 'Jasbir Jassi', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '4:22', 'year': 2013},
            {'song_name': 'Mitti Di Khushboo', 'artist': 'A. Kay', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '4:35', 'year': 2014},
            {'song_name': 'Jhond', 'artist': 'Kulwinder Dhillon', 'genre': 'Punjabi', 'mood': 'Upset', 'duration': '4:08', 'year': 2010},
        ]
    }
}

def create_complete_dataset():
    """Create the complete Excel dataset with all fields"""
    print("Creating complete Excel dataset...")
    
    # Create list to store all data
    data = []
    
    # Image ID counter
    image_id = 1
    
    # Process each emotion and genre
    for emotion in EMOTIONS:
        for genre in GENRES:
            # Get songs for this emotion and genre
            songs = SONGS_DATABASE.get(genre, SONGS_DATABASE['english']).get(emotion, [])
            
            # Create entries for each song
            for i, song in enumerate(songs):
                # Find the corresponding image
                # Calculate which image index this corresponds to
                img_idx = (EMOTIONS.index(emotion) * len(GENRES) + GENRES.index(genre)) * 10 + i
                split = 'train' if img_idx < 900 else 'val'  # First 900 images are training
                img_folder = emotion
                img_num = img_idx % 150  # Max 150 per emotion in train
                
                image_path = f"dataset/{split}/{img_folder}/{img_folder}_{img_num:04d}.jpg"
                
                # Create YouTube search URL
                search_query = f"{song['song_name']} {song['artist']}".replace(' ', '+')
                youtube_url = f"https://www.youtube.com/results?search_query={search_query}"
                
                data.append({
                    'ID': image_id,
                    'Image_Path': image_path,
                    'Mood': song['mood'],
                    'Emotion': emotion.capitalize(),
                    'Genre': genre.capitalize(),
                    'Song_Name': song['song_name'],
                    'Artist': song['artist'],
                    'Song_Genre': song['genre'],
                    'Duration': song['duration'],
                    'Year': song['year'],
                    'YouTube_URL': youtube_url,
                    'Data_Split': split,
                    'Image_Index': img_num
                })
                
                image_id += 1
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Save to Excel with multiple sheets
    with pd.ExcelWriter(EXCEL_PATH, engine='openpyxl') as writer:
        # Main dataset sheet
        df.to_excel(writer, sheet_name='Complete_Dataset', index=False)
        
        # Sheet by mood
        df_mood = df.groupby('Mood').apply(lambda x: x).reset_index(drop=True)
        df_mood.to_excel(writer, sheet_name='By_Mood', index=False)
        
        # Sheet by genre
        df_genre = df.groupby('Genre').apply(lambda x: x).reset_index(drop=True)
        df_genre.to_excel(writer, sheet_name='By_Genre', index=False)
        
        # Summary sheet
        summary = {
            'Total_Records': len(df),
            'Total_Images': df['Image_Path'].nunique(),
            'Mood_Count': df['Mood'].value_counts().to_dict(),
            'Genre_Count': df['Genre'].value_counts().to_dict(),
            'Emotion_Count': df['Emotion'].value_counts().to_dict(),
            'Data_Split': df['Data_Split'].value_counts().to_dict()
        }
        
        summary_data = []
        for key, value in summary.items():
            if isinstance(value, dict):
                for k, v in value.items():
                    summary_data.append({'Category': key, 'Item': k, 'Count': v})
            else:
                summary_data.append({'Category': key, 'Item': '', 'Count': value})
        
        df_summary = pd.DataFrame(summary_data)
        df_summary.to_excel(writer, sheet_name='Summary', index=False)
    
    print(f"\nComplete dataset created successfully!")
    print(f"Location: {EXCEL_PATH}")
    print(f"\nDataset Statistics:")
    print(f"  Total records: {len(df)}")
    print(f"  Unique images: {df['Image_Path'].nunique()}")
    print(f"  Emotions: {df['Emotion'].unique().tolist()}")
    print(f"  Genres: {df['Genre'].unique().tolist()}")
    print(f"  Moods: {df['Mood'].unique().tolist()}")
    print(f"\nExcel Sheets:")
    print(f"  1. Complete_Dataset - All data")
    print(f"  2. By_Mood - Organized by mood")
    print(f"  3. By_Genre - Organized by music genre")
    print(f"  4. Summary - Statistics overview")
    
    return df

if __name__ == '__main__':
    create_complete_dataset()
