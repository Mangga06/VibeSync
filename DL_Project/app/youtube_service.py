"""
Enhanced YouTube Service with Database Integration
"""
import os
import sys
from urllib.parse import quote_plus
from song_database_fixed import SongDatabase

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class YouTubeService:
    def __init__(self):
        """Initialize service with database"""
        # Initialize database
        db_path = os.path.join(os.path.dirname(__file__), 'songs.db')
        self.db = SongDatabase(db_path)
        self.db.populate_initial_data()  # Populate if empty

    @staticmethod
    def _build_search_url(name, artist):
        query = quote_plus(f"{name} {artist}")
        return f"https://www.youtube.com/results?search_query={query}"

    @staticmethod
    def _build_play_url(name, artist):
        # Uses YouTube's built-in search playlist embed to autoplay
        # without requiring any third-party API.
        query = quote_plus(f"{name} {artist}")
        return f"https://www.youtube.com/embed?autoplay=1&listType=search&list={query}"

    def get_recommendations(self, emotion, genre='english', limit=20):
        """Get song recommendations based on emotion AND genre from database"""
        try:
            songs = self.db.get_songs_by_emotion_genre(emotion, genre, limit)

            # Log the session
            self.db.log_user_session(emotion, genre)

            # Format for frontend
            result_songs = []
            for song in songs:
                search_url = song['youtube_url'] or self._build_search_url(song['name'], song['artist'])
                result_songs.append({
                    'name': song['name'],
                    'artist': song['artist'],
                    'url': search_url,
                    'play_url': self._build_play_url(song['name'], song['artist']),
                    'search_query': f"{song['name']} {song['artist']}",
                    'id': song['id'],
                    'year': song['year'],
                    'popularity': song['popularity']
                })

            return result_songs

        except Exception as e:
            print(f"Error getting recommendations: {e}")
            return self._get_fallback_songs(emotion, genre, limit)

    def _get_fallback_songs(self, emotion, genre, limit=20):
        """Fallback method if database fails"""
        fallback_songs = {
            'happy': [
                {'name': 'Happy', 'artist': 'Pharrell Williams'},
                {'name': 'Walking on Sunshine', 'artist': 'Katrina and The Waves'},
                {'name': 'Uptown Funk', 'artist': 'Bruno Mars'}
            ],
            'sad': [
                {'name': 'Someone Like You', 'artist': 'Adele'},
                {'name': 'Tears in Heaven', 'artist': 'Eric Clapton'},
                {'name': 'Hello', 'artist': 'Adele'}
            ],
            'neutral': [
                {'name': 'Blinding Lights', 'artist': 'The Weeknd'},
                {'name': 'Watermelon Sugar', 'artist': 'Harry Styles'},
                {'name': 'Levitating', 'artist': 'Dua Lipa'}
            ]
        }

        songs = fallback_songs.get(emotion.lower(), fallback_songs['neutral'])[:limit]
        result_songs = []
        for song in songs:
            search_query = f"{song['name']} {song['artist']}"
            youtube_url = self._build_search_url(song['name'], song['artist'])
            result_songs.append({
                'name': song['name'],
                'artist': song['artist'],
                'url': youtube_url,
                'play_url': self._build_play_url(song['name'], song['artist']),
                'search_query': search_query
            })

        return result_songs

    def search_songs(self, query, limit=10):
        """Search for songs in database"""
        try:
            songs = self.db.search_songs(query, limit)
            result_songs = []
            for song in songs:
                search_url = song['youtube_url'] or self._build_search_url(song['name'], song['artist'])
                result_songs.append({
                    'name': song['name'],
                    'artist': song['artist'],
                    'url': search_url,
                    'play_url': self._build_play_url(song['name'], song['artist']),
                    'search_query': f"{song['name']} {song['artist']}",
                    'id': song['id'],
                    'emotion': song['emotion'],
                    'genre': song['genre']
                })
            return result_songs
        except Exception as e:
            print(f"Error searching songs: {e}")
            # Fallback to YouTube search
            fallback_name = query or "Song"
            youtube_url = f'https://www.youtube.com/results?search_query={quote_plus(query)}'
            return [{
                'name': fallback_name,
                'artist': 'Search Result',
                'url': youtube_url,
                'play_url': self._build_play_url(fallback_name, 'Search Result')
            }]

    def add_song(self, name, artist, genre, emotion, year=None):
        """Add a new song to the database"""
        try:
            youtube_url = self._build_search_url(name, artist)
            song_id = self.db.add_song(name, artist, genre, emotion, youtube_url=youtube_url, year=year)
            return song_id
        except Exception as e:
            print(f"Error adding song: {e}")
            return None

    def update_song_popularity(self, song_id):
        """Update song popularity when played"""
        try:
            self.db.update_song_popularity(song_id)
        except Exception as e:
            print(f"Error updating popularity: {e}")

    def get_popular_songs(self, emotion=None, genre=None, limit=10):
        """Get most popular songs"""
        try:
            songs = self.db.get_popular_songs(emotion, genre, limit)
            result_songs = []
            for song in songs:
                search_url = song['youtube_url'] or self._build_search_url(song['name'], song['artist'])
                result_songs.append({
                    'name': song['name'],
                    'artist': song['artist'],
                    'url': search_url,
                    'play_url': self._build_play_url(song['name'], song['artist']),
                    'search_query': f"{song['name']} {song['artist']}",
                    'id': song['id'],
                    'emotion': song['emotion'],
                    'genre': song['genre'],
                    'popularity': song['popularity']
                })
            return result_songs
        except Exception as e:
            print(f"Error getting popular songs: {e}")
            return []

    def get_database_stats(self):
        """Get database statistics"""
        try:
            return self.db.get_stats()
        except Exception as e:
            print(f"Error getting stats: {e}")
            return {}
