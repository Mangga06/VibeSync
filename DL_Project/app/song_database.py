"""
Database models and utilities for the emotion-based song recommender
"""
import sqlite3
import os
from datetime import datetime
import json

class SongDatabase:
    def __init__(self, db_path='songs.db'):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Initialize the database with tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Create songs table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS songs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                artist TEXT NOT NULL,
                genre TEXT NOT NULL,
                emotion TEXT NOT NULL,
                youtube_url TEXT,
                spotify_url TEXT,
                duration INTEGER,
                year INTEGER,
                popularity INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Create user_sessions table for tracking
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_sessions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                emotion TEXT NOT NULL,
                genre TEXT NOT NULL,
                song_id INTEGER,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (song_id) REFERENCES songs (id)
            )
        ''')

        # Create indexes for better performance
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_emotion_genre ON songs(emotion, genre)')
        cursor.execute('CREATE INDEX IF NOT EXISTS idx_popularity ON songs(popularity DESC)')

        conn.commit()
        conn.close()

    def add_song(self, name, artist, genre, emotion, youtube_url=None, spotify_url=None,
                 duration=None, year=None, popularity=0):
        """Add a new song to the database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO songs (name, artist, genre, emotion, youtube_url, spotify_url,
                             duration, year, popularity)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (name, artist, genre, emotion, youtube_url, spotify_url, duration, year, popularity))

        song_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return song_id

    def get_songs_by_emotion_genre(self, emotion, genre, limit=20):
        """Get songs for a specific emotion and genre"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT id, name, artist, genre, emotion, youtube_url, spotify_url,
                   duration, year, popularity
            FROM songs
            WHERE emotion = ? AND genre = ?
            ORDER BY popularity DESC, RANDOM()
            LIMIT ?
        ''', (emotion, genre, limit))

        songs = []
        for row in cursor.fetchall():
            song = {
                'id': row[0],
                'name': row[1],
                'artist': row[2],
                'genre': row[3],
                'emotion': row[4],
                'youtube_url': row[5],
                'spotify_url': row[6],
                'duration': row[7],
                'year': row[8],
                'popularity': row[9]
            }
            songs.append(song)

        conn.close()
        return songs

    def update_song_popularity(self, song_id, increment=1):
        """Update song popularity when played"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            UPDATE songs
            SET popularity = popularity + ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (increment, song_id))

        conn.commit()
        conn.close()

    def log_user_session(self, emotion, genre, song_id=None):
        """Log user interaction"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            INSERT INTO user_sessions (emotion, genre, song_id)
            VALUES (?, ?, ?)
        ''', (emotion, genre, song_id))

        conn.commit()
        conn.close()

    def get_popular_songs(self, emotion=None, genre=None, limit=10):
        """Get most popular songs, optionally filtered by emotion/genre"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        query = '''
            SELECT id, name, artist, genre, emotion, youtube_url, spotify_url,
                   duration, year, popularity
            FROM songs
        '''
        params = []

        conditions = []
        if emotion:
            conditions.append('emotion = ?')
            params.append(emotion)
        if genre:
            conditions.append('genre = ?')
            params.append(genre)

        if conditions:
            query += ' WHERE ' + ' AND '.join(conditions)

        query += ' ORDER BY popularity DESC LIMIT ?'
        params.append(limit)

        cursor.execute(query, params)

        songs = []
        for row in cursor.fetchall():
            song = {
                'id': row[0],
                'name': row[1],
                'artist': row[2],
                'genre': row[3],
                'emotion': row[4],
                'youtube_url': row[5],
                'spotify_url': row[6],
                'duration': row[7],
                'year': row[8],
                'popularity': row[9]
            }
            songs.append(song)

        conn.close()
        return songs

    def search_songs(self, query, limit=10):
        """Search songs by name or artist"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        search_term = f'%{query}%'
        cursor.execute('''
            SELECT id, name, artist, genre, emotion, youtube_url, spotify_url,
                   duration, year, popularity
            FROM songs
            WHERE name LIKE ? OR artist LIKE ?
            ORDER BY popularity DESC
            LIMIT ?
        ''', (search_term, search_term, limit))

        songs = []
        for row in cursor.fetchall():
            song = {
                'id': row[0],
                'name': row[1],
                'artist': row[2],
                'genre': row[3],
                'emotion': row[4],
                'youtube_url': row[5],
                'spotify_url': row[6],
                'duration': row[7],
                'year': row[8],
                'popularity': row[9]
            }
            songs.append(song)

        conn.close()
        return songs

    def get_stats(self):
        """Get database statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        stats = {}

        # Total songs
        cursor.execute('SELECT COUNT(*) FROM songs')
        stats['total_songs'] = cursor.fetchone()[0]

        # Songs by emotion
        cursor.execute('SELECT emotion, COUNT(*) FROM songs GROUP BY emotion')
        stats['songs_by_emotion'] = dict(cursor.fetchall())

        # Songs by genre
        cursor.execute('SELECT genre, COUNT(*) FROM songs GROUP BY genre')
        stats['songs_by_genre'] = dict(cursor.fetchall())

        # Total sessions
        cursor.execute('SELECT COUNT(*) FROM user_sessions')
        stats['total_sessions'] = cursor.fetchone()[0]

        conn.close()
        return stats

    def populate_initial_data(self):
        """Populate database with initial song data"""
        # Check if data already exists
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM songs')
        count = cursor.fetchone()[0]
        conn.close()

        if count > 0:
            print(f"Database already has {count} songs. Skipping initial population.")
            return

        print("Populating database with initial song data...")

        # Initial song data (same as before but now stored in DB)
        songs_data = {
'english': {
                'happy': [
                    {'name': 'Happy', 'artist': 'Pharrell Williams', 'year': 2013},
                    {"name": "Don't Stop Me Now", 'artist': 'Queen', 'year': 1978},
                    {'name': 'Walking on Sunshine', 'artist': 'Katrina and The Waves', 'year': 1985},
                    {'name': 'Uptown Funk', 'artist': 'Bruno Mars', 'year': 2014},
                ],
                'sad': [
                    {'name': 'Someone Like You', 'artist': 'Adele', 'year': 2011},
                ],
                'neutral': [
                    {'name': 'Blinding Lights', 'artist': 'The Weeknd', 'year': 2019},
                ]
            },
            'bollywood': {
                'happy': [
                    {'name': 'Badtameez Dil', 'artist': 'Benny Dayal', 'year': 2013},
                    {'name': 'London Thumakda', 'artist': 'Labh Janjua', 'year': 2012},
                    {'name': 'Gallan Goodiyaan', 'artist': 'Yashita Sharma', 'year': 2016},
                    {'name': 'Malhari', 'artist': 'Vishal Dadlani', 'year': 2016},
                    {'name': 'Chikni Chameli', 'artist': 'Aishwarya Rai', 'year': 2012},
                    {'name': 'Kala Chashma', 'artist': 'Badshah', 'year': 2016},
                    {'name': 'Baby Doll', 'artist': 'Meet Bros', 'year': 2014},
                    {'name': 'Tunak Tunak Tun', 'artist': 'Daler Mehndi', 'year': 2003},
                ],
                'sad': [
                    {'name': 'Tum Hi Ho', 'artist': 'Arijit Singh', 'year': 2013},
                    {'name': 'Channa Mereya', 'artist': 'Arijit Singh', 'year': 2016},
                    {'name': 'Phir Le Aya Dil', 'artist': 'Arijit Singh', 'year': 2016},
                    {'name': 'Jeene Laga Hoon', 'artist': 'Atif Aslam', 'year': 2012},
                    {'name': 'Tera Ban Jaunga', 'artist': 'Akasa Singh', 'year': 2019},
                    {'name': 'Dil Diyan Gallan', 'artist': 'Atif Aslam', 'year': 2018},
                ],
                'neutral': [
                    {'name': 'Kal Ho Naa Ho', 'artist': 'Sonu Nigam', 'year': 2003},
                    {'name': 'Tum Se Hi', 'artist': 'Mohit Chauhan', 'year': 2008},
                    {'name': 'Pehla Nasha', 'artist': 'Udit Narayan', 'year': 1992},
                ],
                'angry': [
                    {'name': 'Kala Chashma', 'artist': 'Badshah', 'year': 2016},
                    {'name': 'Rockstar', 'artist': 'Ranbir Kapoor', 'year': 2011},
                    {'name': 'Swag Se Swagat', 'artist': 'Vishal Mishra', 'year': 2017},
                ],
                'surprise': [
                    {'name': 'Muqabla', 'artist': 'Yo Yo Honey Singh', 'year': 2021},
                    {'name': 'Vaathi Coming', 'artist': 'G. V. Prakash', 'year': 2023},
                ],
                'upset': [
                    {'name': 'Phir Bhi Tumko Chaahunga', 'artist': 'Arijit Singh', 'year': 2016},
                ]
            },
            'hindi': {
                'happy': [
                    {'name': 'Aashiqui 2 Title Track', 'artist': 'Ankit Tiwari', 'year': 2013},
                    {'name': 'Zara Sa', 'artist': 'Shreya Ghoshal', 'year': 2012},
                ],
                'sad': [
                    {'name': 'Hamari Adhuri Kahani', 'artist': 'Jeetu Sharma', 'year': 2015},
                ]
            },
            'punjabi': {
                'happy': [
                    {'name': 'Laung Laachi', 'artist': 'Mannat Noor', 'year': 2018},
                    {'name': 'Proper Patola', 'artist': 'Diljit Dosanjh', 'year': 2017},
                    {'name': 'Qismat', 'artist': 'Ammy Virk', 'year': 2018},
                    {'name': 'Lehenga', 'artist': 'Gurlez Akhtar', 'year': 2019},
                    {'name': 'High Rated Gabru', 'artist': 'Nawab', 'year': 2017},
                    {'name': 'Supreme', 'artist': 'Guru Randhawa', 'year': 2021},
                    {'name': 'Naagan', 'artist': 'Ninja', 'year': 2021},
                ],
                'sad': [
                    {'name': 'Bapu Zimidar', 'artist': 'Panjabi MC', 'year': 2002},
                    {'name': 'Kali Jotta', 'artist': 'Neha Kakkar', 'year': 2018},
                ],
                'neutral': [
                    {'name': '8 Parche', 'artist': 'Prabh Gill', 'year': 2018},
                ],
                'angry': [
                    {'name': 'Bamb', 'artist': 'Guru Randhawa', 'year': 2020},
                ]
            }

                    {"name": "Don't Stop Me Now", 'artist': 'Queen', 'year': 1978},
                    {'name': 'Walking on Sunshine', 'artist': 'Katrina and The Waves', 'year': 1985},
                    {'name': 'Uptown Funk', 'artist': 'Bruno Mars', 'year': 2014},
                    {'name': 'Shake It Off', 'artist': 'Taylor Swift', 'year': 2014},
                    {"name": "Can't Stop the Feeling", 'artist': 'Justin Timberlake', 'year': 2016},
                    {'name': 'Roar', 'artist': 'Katy Perry', 'year': 2013},
                    {'name': 'Good Vibrations', 'artist': 'The Beach Boys', 'year': 1966},
                    {'name': 'I Gotta Feeling', 'artist': 'Black Eyed Peas', 'year': 2009},
                    {'name': 'Dynamite', 'artist': 'BTS', 'year': 2020},
                    {'name': 'Shut Up and Dance', 'artist': 'Walk The Moon', 'year': 2014},
                    {'name': 'Happy Days', 'artist': 'Frank Sinatra', 'year': 1968},
                    {'name': 'Best Day of My Life', 'artist': 'American Authors', 'year': 2013},
                    {'name': 'Feel Good Inc', 'artist': 'Gorillaz', 'year': 2005},
                    {'name': 'Dog Days Are Over', 'artist': 'Florence + The Machine', 'year': 2009},
                    {'name': 'On Top of the World', 'artist': 'Imagine Dragons', 'year': 2012},
                    {'name': 'Counting Stars', 'artist': 'OneRepublic', 'year': 2013},
                    {'name': 'Radioactive', 'artist': 'Imagine Dragons', 'year': 2012},
                    {'name': 'Wake Me Up', 'artist': 'Avicii', 'year': 2013},
                    {"name": "Can't Hold Us", 'artist': 'Macklemore', 'year': 2011}
                ],
                'sad': [
                    {'name': 'Someone Like You', 'artist': 'Adele', 'year': 2011},
                    {'name': 'Tears in Heaven', 'artist': 'Eric Clapton', 'year': 1992},
                    {'name': 'My Heart Will Go On', 'artist': 'Celine Dion', 'year': 1997},
                    {'name': 'Hurt', 'artist': 'Johnny Cash', 'year': 2002},
                    {'name': 'Nothing Compares 2 U', 'artist': 'Sinead O Connor', 'year': 1990},
                    {'name': 'Hello', 'artist': 'Adele', 'year': 2015},
                    {'name': 'All of Me', 'artist': 'John Legend', 'year': 2013},
                    {'name': 'Skinny Love', 'artist': 'Birdy', 'year': 2011},
                    {'name': 'The Night We Met', 'artist': 'Lord Huron', 'year': 2015},
                    {'name': 'Fix You', 'artist': 'Coldplay', 'year': 2005},
                    {'name': 'The Sound of Silence', 'artist': 'Simon and Garfunkel', 'year': 1964},
                    {'name': 'Everybody Hurts', 'artist': 'R.E.M.', 'year': 1992},
                    {'name': 'Yesterday', 'artist': 'The Beatles', 'year': 1965},
                    {'name': 'Angel', 'artist': 'Sarah McLachlan', 'year': 1997},
                    {'name': 'Fade to Black', 'artist': 'Metallica', 'year': 1984},
                    {'name': 'Nothing Else Matters', 'artist': 'Metallica', 'year': 1991},
                    {'name': 'Dream On', 'artist': 'Aerosmith', 'year': 1973},
                    {'name': 'Back to Black', 'artist': 'Amy Winehouse', 'year': 2006},
                    {'name': 'Rehab', 'artist': 'Amy Winehouse', 'year': 2006},
                    {'name': 'Wake Me Up When September Ends', 'artist': 'Green Day', 'year': 2004}
                ],
                'surprise': [
                    {'name': 'Pink Panther Theme', 'artist': 'Henry Mancini', 'year': 1963},
                    {'name': 'Bad to the Bone', 'artist': 'George Thorogood', 'year': 1982},
                    {'name': 'Smooth Criminal', 'artist': 'Michael Jackson', 'year': 1987},
                    {'name': 'Wannabe', 'artist': 'Spice Girls', 'year': 1996},
                    {'name': 'Power', 'artist': 'Kanye West', 'year': 2010},
                    {'name': 'Stronger', 'artist': 'Kanye West', 'year': 2007},
                    {'name': 'Sir Duke', 'artist': 'Stevie Wonder', 'year': 1976},
                    {'name': 'Uptown Girl', 'artist': 'Billy Joel', 'year': 1983},
                    {'name': 'Bohemian Rhapsody', 'artist': 'Queen', 'year': 1975},
                    {'name': 'We Will Rock You', 'artist': 'Queen', 'year': 1977},
                    {'name': 'Eye of the Tiger', 'artist': 'Survivor', 'year': 1982},
                    {'name': 'Jump', 'artist': 'Van Halen', 'year': 1983},
                    {'name': 'Let It Snow', 'artist': 'Dean Martin', 'year': 1959},
                    {'name': 'Jingle Bells', 'artist': 'Bobby Helms', 'year': 1957},
                    {'name': 'Celebration', 'artist': 'Kool and The Gang', 'year': 1980},
                    {'name': 'September', 'artist': 'Earth Wind and Fire', 'year': 1978},
                    {'name': 'Happy', 'artist': 'Pharrell Williams', 'year': 2013},
                    {'name': 'Best Day of My Life', 'artist': 'American Authors', 'year': 2013},
                    {"name": "Can't Stop the Feeling", 'artist': 'Justin Timberlake', 'year': 2016},
                    {'name': 'Shake It Off', 'artist': 'Taylor Swift', 'year': 2014}
                ],
                'angry': [
                    {'name': 'Enter Sandman', 'artist': 'Metallica', 'year': 1991},
                    {'name': 'Smells Like Teen Spirit', 'artist': 'Nirvana', 'year': 1991},
                    {'name': 'Back in Black', 'artist': 'AC DC', 'year': 1980},
                    {'name': 'Thunderstruck', 'artist': 'AC DC', 'year': 1990},
                    {'name': 'Crazy Train', 'artist': 'Ozzy Osbourne', 'year': 1980},
                    {'name': 'Breaking the Habit', 'artist': 'Linkin Park', 'year': 2003},
                    {'name': 'Numb', 'artist': 'Linkin Park', 'year': 2003},
                    {'name': 'In the End', 'artist': 'Linkin Park', 'year': 2000},
                    {'name': 'Killing in the Name', 'artist': 'Rage Against the Machine', 'year': 1992},
                    {'name': 'Bombtrack', 'artist': 'Rage Against the Machine', 'year': 1992},
                    {'name': 'Parkinson', 'artist': 'Metallica', 'year': 1991},
                    {'name': 'Master of Puppets', 'artist': 'Metallica', 'year': 1986},
                    {'name': 'One', 'artist': 'Metallica', 'year': 1988},
                    {'name': 'Sad But True', 'artist': 'Metallica', 'year': 1991},
                    {'name': 'Lithium', 'artist': 'Nirvana', 'year': 1991},
                    {'name': 'Come As You Are', 'artist': 'Nirvana', 'year': 1991},
                    {'name': 'Heart-Shaped Box', 'artist': 'Nirvana', 'year': 1993},
                    {'name': 'Bulls on Parade', 'artist': 'Rage Against the Machine', 'year': 1996},
                    {'name': 'Sleep Now in the Fetus', 'artist': 'Rage Against the Machine', 'year': 1992},
                    {'name': 'Guerrilla Radio', 'artist': 'Rage Against the Machine', 'year': 1999}
                ],
                'neutral': [
                    {'name': 'Sunflower', 'artist': 'Post Malone', 'year': 2018},
                    {'name': 'Lovely', 'artist': 'Billie Eilish', 'year': 2017},
                    {'name': 'Circles', 'artist': 'Post Malone', 'year': 2019},
                    {'name': 'Watermelon Sugar', 'artist': 'Harry Styles', 'year': 2019},
                    {'name': 'Butter', 'artist': 'BTS', 'year': 2021},
                    {'name': 'Stay', 'artist': 'The Kid LAROI', 'year': 2021},
                    {'name': 'As It Was', 'artist': 'Harry Styles', 'year': 2022},
                    {'name': 'Easy On Me', 'artist': 'Adele', 'year': 2021},
                    {'name': 'Bad Habit', 'artist': 'Steve Lacy', 'year': 2021},
                    {'name': 'Anti-Hero', 'artist': 'Taylor Swift', 'year': 2022},
                    {'name': 'Heat Waves', 'artist': 'Glass Animals', 'year': 2020},
                    {'name': 'Blinding Lights', 'artist': 'The Weeknd', 'year': 2019},
                    {'name': 'Save Your Tears', 'artist': 'The Weeknd', 'year': 2020},
                    {'name': 'Levitating', 'artist': 'Dua Lipa', 'year': 2020},
                    {'name': 'Stay', 'artist': 'The Kid LAROI and Justin Bieber', 'year': 2021},
                    {'name': 'Peaches', 'artist': 'Justin Bieber', 'year': 2021},
                    {'name': 'Montero', 'artist': 'Lil Nas X', 'year': 2021},
                    {'name': 'Industry Baby', 'artist': 'Lil Nas X', 'year': 2021},
                    {'name': 'Kiss Me More', 'artist': 'Doja Cat', 'year': 2021},
                    {'name': 'Good 4 U', 'artist': 'Olivia Rodrigo', 'year': 2021}
                ],
                'upset': [
                    {'name': 'Nothing Compares 2 U', 'artist': 'Sinead O Connor', 'year': 1990},
                    {'name': 'Un-Break My Heart', 'artist': 'Toni Braxton', 'year': 1996},
                    {'name': 'I Will Always Love You', 'artist': 'Whitney Houston', 'year': 1992},
                    {'name': 'All By Myself', 'artist': 'Eric Carmen', 'year': 1975},
                    {'name': 'Hello', 'artist': 'Adele', 'year': 2015},
                    {'name': 'Cry Me a River', 'artist': 'Justin Timberlake', 'year': 2002},
                    {'name': 'Breathe Me', 'artist': 'Sia', 'year': 2004},
                    {'name': 'Chasing Cars', 'artist': 'Snow Patrol', 'year': 2006},
                    {'name': 'The Scientist', 'artist': 'Coldplay', 'year': 2002},
                    {'name': 'Every Breath You Take', 'artist': 'The Police', 'year': 1983},
                    {'name': 'My Immortal', 'artist': 'Evanescence', 'year': 2003},
                    {'name': 'Bring Me to Life', 'artist': 'Evanescence', 'year': 2003},
                    {'name': 'Hello', 'artist': 'Adele', 'year': 2015},
                    {'name': 'Someone Like You', 'artist': 'Adele', 'year': 2011},
                    {'name': 'When I Was Your Man', 'artist': 'Bruno Mars', 'year': 2012},
                    {'name': 'Say Something', 'artist': 'A Great Big World', 'year': 2013},
                    {'name': 'Torn', 'artist': 'Natalie Imbruglia', 'year': 1997},
                    {'name': 'Wrecking Ball', 'artist': 'Miley Cyrus', 'year': 2013},
                    {'name': 'The Reason', 'artist': 'Hoobastank', 'year': 2005},
                    {'name': 'Irreplaceable', 'artist': 'Beyonce', 'year': 2006}
                ]
            }
        }

        # Add all songs to database
        for genre, emotions in songs_data.items():
            for emotion, songs in emotions.items():
                for song in songs:
                    youtube_url = f"https://www.youtube.com/results?search_query={song['name']}+{song['artist']}".replace(' ', '+')
                    self.add_song(
                        name=song['name'],
                        artist=song['artist'],
                        genre=genre,
                        emotion=emotion,
                        youtube_url=youtube_url,
                        year=song.get('year'),
                        popularity=0
                    )

        print("Database populated with initial data!")

    def export_to_json(self, filename='songs_backup.json'):
        """Export all songs to JSON file"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('SELECT * FROM songs')
        columns = [desc[0] for desc in cursor.description]
        songs = [dict(zip(columns, row)) for row in cursor.fetchall()]

        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(songs, f, indent=2, ensure_ascii=False, default=str)

        conn.close()
        print(f"Exported {len(songs)} songs to {filename}")

    def import_from_json(self, filename='songs_backup.json'):
        """Import songs from JSON file"""
        with open(filename, 'r', encoding='utf-8') as f:
            songs = json.load(f)

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        for song in songs:
            cursor.execute('''
                INSERT OR REPLACE INTO songs
                (id, name, artist, genre, emotion, youtube_url, spotify_url,
                 duration, year, popularity, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                song.get('id'), song['name'], song['artist'], song['genre'],
                song['emotion'], song.get('youtube_url'), song.get('spotify_url'),
                song.get('duration'), song.get('year'), song.get('popularity', 0),
                song.get('created_at'), song.get('updated_at')
            ))

        conn.commit()
        conn.close()
        print(f"Imported {len(songs)} songs from {filename}")


if __name__ == "__main__":
    # Initialize and populate database
    db = SongDatabase()
    db.populate_initial_data()

    # Print stats
    stats = db.get_stats()
    print("\nDatabase Statistics:")
    print(f"Total songs: {stats['total_songs']}")
    print(f"Songs by emotion: {stats['songs_by_emotion']}")
    print(f"Songs by genre: {stats['songs_by_genre']}")
    print(f"Total sessions: {stats['total_sessions']}")