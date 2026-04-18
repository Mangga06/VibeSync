import pandas as pd

songs = []

# Happy English (20)
for s, a in [
    ('Happy', 'Pharrell'), ("Don't Stop Me Now", 'Queen'), ('Walking on Sunshine', 'Katrina'),
    ('Uptown Funk', 'Bruno Mars'), ('Shake It Off', 'Taylor Swift'), ("Can't Stop the Feeling", 'Justin'),
    ('Roar', 'Katy Perry'), ('Good Vibrations', 'Beach Boys'), ('I Gotta Feeling', 'Black Eyed Peas'),
    ('Dynamite', 'BTS'), ('Level Up', 'Ciara'), ('Stronger', 'Kanye'), ('Mr Brightside', 'Killers'),
    ('Viva La Vida', 'Coldplay'), ('Get Lucky', 'Daft Punk'), ('Uptown Girl', 'Billy Joel'),
    ('Dancing Queen', 'ABBA'), ('September', 'Earth Wind Fire'), ('Best Day of My Life', 'American Authors'),
    ('Feel Good Inc', 'Gorillaz')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'happy', 'genre': 'english'})

# Sad English (20)
for s, a in [
    ('Someone Like You', 'Adele'), ('Tears in Heaven', 'Eric Clapton'), ('My Heart Will Go On', 'Celine Dion'),
    ('Hurt', 'Johnny Cash'), ('Nothing Compares 2 U', 'Sinead'), ('Hello', 'Adele'), ('All of Me', 'John Legend'),
    ('Skinny Love', 'Birdy'), ('The Night We Met', 'Lord Huron'), ('Fix You', 'Coldplay'), ('The Scientist', 'Coldplay'),
    ('Every Breath You Take', 'Police'), ('Everybody Hurts', 'REM'), ('Yesterday', 'Beatles'), ('Let It Be', 'Beatles'),
    ('Nothing Else Matters', 'Metallica'), ('Fade to Black', 'Metallica'), ('Dream On', 'Aerosmith'), ('Cry Me a River', 'Justin')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'sad', 'genre': 'english'})

# Surprise English (20)
for s, a in [
    ('Pink Panther Theme', 'Henry Mancini'), ('Bad to the Bone', 'George Thorogood'), ('Smooth Criminal', 'MJ'),
    ('Wannabe', 'Spice Girls'), ('Power', 'Kanye'), ('Stronger', 'Kanye'), ('Sir Duke', 'Stevie Wonder'),
    ('ABC', 'Jackson 5'), ('I Want You Back', 'Jackson 5'), ('Billie Jean', 'MJ'), ('Thriller', 'MJ'),
    ('Beat It', 'MJ'), ('Man in the Mirror', 'MJ'), ('Earth Song', 'MJ'), ('What Makes You Beautiful', 'OneD'),
    ('Story of My Life', 'OneD'), ('Best Song Ever', 'OneD'), ('Drag Me Down', 'OneD'), ('Night Changes', 'OneD'),
    ('Steal My Girl', 'OneD')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'surprise', 'genre': 'english'})

# Angry English (20)
for s, a in [
    ('Enter Sandman', 'Metallica'), ('Smells Like Teen Spirit', 'Nirvana'), ('Back in Black', 'ACDC'),
    ('Thunderstruck', 'ACDC'), ('Crazy Train', 'Ozzy'), ('Breaking the Habit', 'Linkin Park'), ('Numb', 'Linkin Park'),
    ('In the End', 'Linkin Park'), ('Killing in the Name', 'Rage'), ('Bombtrack', 'Rage'), ('Bulls on Parade', 'Rage'),
    ('Wake Up', 'Rage'), ('Testify', 'Rage'), ('Guerrilla Radio', 'Rage'), ('Stairway to Heaven', 'Led Zeppelin'),
    ('Whole Lotta Love', 'Led Zeppelin'), ('Kashmir', 'Led Zeppelin'), ('Immigrant Song', 'Led Zeppelin'),
    ('Black Dog', 'Led Zeppelin'), ('Rock and Roll', 'Led Zeppelin')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'angry', 'genre': 'english'})

# Neutral English (20)
for s, a in [
    ('Sunflower', 'Post Malone'), ('Lovely', 'Billie Eilish'), ('Circles', 'Post Malone'),
    ('Watermelon Sugar', 'Harry Styles'), ('Butter', 'BTS'), ('Stay', 'Kid LAROI'), ('As It Was', 'Harry Styles'),
    ('Easy On Me', 'Adele'), ('Bad Habit', 'Steve Lacy'), ('Anti-Hero', 'Taylor Swift'), ('Comfortably Numb', 'Pink Floyd'),
    ('Wish You Were Here', 'Pink Floyd'), ('Time', 'Pink Floyd'), ('Money', 'Pink Floyd'),
    ('Another Brick in the Wall', 'Pink Floyd'), ('Hey You', 'Pink Floyd'), ('Mother', 'Pink Floyd'),
    ('Learning to Fly', 'Pink Floyd'), ('The Show Must Go On', 'Queen'), ('Bohemian Rhapsody', 'Queen')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'neutral', 'genre': 'english'})

# Upset English (20)
for s, a in [
    ('Un-Break My Heart', 'Toni Braxton'), ('I Will Always Love You', 'Whitney'), ('All By myself', 'Eric Carmen'),
    ('Breathe Me', 'Sia'), ('Chasing Cars', 'Snow Patrol'), ('Because You Loved Me', 'Celine Dion'),
    ('If You Asked Me To', 'Celine Dion'), ('Beauty and the Beast', 'Celine Dion'), ('Think Twice', 'Celine Dion'),
    ('Only One Road', 'Celine Dion'), ('Falling Into You', 'Celine Dion'), ('The Power of Love', 'Celine Dion'),
    ('No Matter What', 'Boyzone'), ('Words', 'Boyzone'), ('Father and Son', 'Boyzone'),
    ('Time to Say Goodbye', 'Andrea Bocelli'), ('My Way', 'Frank Sinatra'), ('Stand By Me', 'Ben E King'),
    ('End of the Road', 'Boyz II Men'), ('I Have Nothing', 'Whitney')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'upset', 'genre': 'english'})

# Bollywood Happy (20)
for s, a in [
    ('Kar Gayi Chull', 'Kapoor and Sons'), ('Badtameez Dil', 'Yeh Jawaani'), ('London Thumakda', 'Queen'),
    ('Morni', 'Badhaai Ho'), ('Dilbaro', 'Raazi'), ('Nacho Nacho', 'Dhoom 3'), ('Munda Sona', 'Shershaah'),
    ('Ghungroo', 'War'), ('Proper Patola', 'Namaste England'), ('Ek Do Teen', 'Tezaab'), ('Kajra Rebab', 'Jab We Met'),
    ('Swag Se Swagat', 'Tiger Zinda Hai'), ('Chalti Ka Naam Gaadi', 'Kishore Kumar'), ('Aithey Aa', 'War'),
    ('Ranjha', 'Shershaah'), ('Raat Bari', 'Bhoot'), ('Tamma Tamma Loge', 'Thanedar'),
    ('Sheela Ki Jawani', 'Tees Maar Khan'), ('Mast Mal', 'Dhoom 2'), ('Dhoom Machale', 'Dhoom')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'happy', 'genre': 'bollywood'})

# Bollywood Sad (20)
for s, a in [
    ('Channa Mereya', 'Ae Dil Hai Mushkil'), ('Tum Hi Ho', 'Aashiqui 2'), ('Agar Tum Saath Ho', 'Tamasha'),
    ('Muskurane Ki Wajah', 'CityLights'), ('Humnava', 'Hamari Adhuri Kahani'), ('Moh Moh Ke Dhaage', 'Dum Laga Ke Haisha'),
    ('Kinna Sona', 'Junooniyat'), ('Binte Dil', 'Kabir Singh'), ('Raat Din', 'Fikar'), ('Kabira', 'Yeh Jawaani'),
    ('Saiyaan', 'Kailash Kher'), ('Woh', 'Raaz'), ('Mitti Di Khushboo', 'Ayushmann'), ('Piyu Bole', 'Parades'),
    ('Kuch Is Tara', 'Aamir'), ('Judai', 'Alka Yagnik'), ('Aashiqui', 'Aashiqui'), ('Mere Haath Mein', 'Fanaa'),
    ('Chura Liya Hai Tumne', 'Yaadon Ki Baaraat'), ('Jab Koi Baat Bigad Jaye', 'Jurm')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'sad', 'genre': 'bollywood'})

# Bollywood Surprise (20)
for s, a in [
    ('Dhoom Machale', 'Dhoom'), ('Kala Chashma', 'Barfi'), ('Swag Se Swagat', 'Tiger Zinda Hai'),
    ('Lungi Dance', 'Chennai Express'), ('Malik', 'Dhoom 3'), ('Party All Night', 'Jackie Chan'),
    ('Mashallah', 'Ek Tha Tiger'), ('Jhoom Barabar Jhoom', 'Lage Raho Munna Bhai'), ('Kamli', 'Dhoom 3'),
    ('Krrish', 'Krrish'), ('Chitti Ghee Kul', 'Krrish 3'), ('Dil Ka Rishta', 'Dil Ka Rishta'),
    ('Mundian To Bach Ke', 'Panjabi MC'), ('Kaisi Dilli Kudhu', 'Khosla Ka Ghosla'), ('Disco Deewane', 'Zahra'),
    ('Aap Ki Khatir', 'Aap Ki Khatir'), ('Jab Se Tere Naina', 'Saawariya'), ('Ainvayi Ainvayi', 'Band Baaja Baaraat'),
    ('Munni Badnaam Hui', 'Dabangg'), ('Fevicol Se', 'Dabangg 2')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'surprise', 'genre': 'bollywood'})

# Bollywood Angry (20)
for s, a in [
    ('Satan', 'Satyameva Jayate'), ('Makhna', 'Drive'), ('Wakhra Swag', 'Nawab'), ('Badtameez Dil', 'Barfi'),
    ('Character Dheela', 'Ready'), ('Darr', 'PK'), ('Jugni', 'Bullet Train'), ('Maahi', 'Highway'),
    ('Rang Sharbat', 'Bhaag Milkha Bhaag'), ('Killing Veerappan', 'Killing Veerappan'), ('Zinda', 'Zinda'),
    ('Tanha Tanha', 'Border'), ('Jashn-e-Ishqa', 'Gulaab Gang'), ('Khwaja Ki Sooniyon', 'Rang Rasiya'),
    ('Shiv Tandav', 'Shiv Tandav Stotram'), ('Agnee', 'Agnee'), ('Dhoom', 'Dhoom'), ('Abhi Toh', 'Shiv Bhajan'),
    ('Bhula Gaya', 'Murder'), ('Jhalak', 'Dhoom 2')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'angry', 'genre': 'bollywood'})

# Bollywood Neutral (20)
for s, a in [
    ('Raanjhanaa', 'Raanjhanaa'), ('Ilzaam', 'PK'), ('Jeene Laga', 'Ramaiya Vastavaiya'),
    ('Phir Le Aya Dil', 'Barfi'), ('Kashmir', 'Shreya Ghoshal'), ('Tum Jo Miley', 'Rashid'), ('Buddhu', 'Mann'),
    ('Nazar', 'Luka Chuppi'), ('Tum Se Hi', 'Jab We Met'), ('Saware', 'Bhaag Milkha Bhaag'),
    ('Agar Tum Mil Jao', 'Shabd'), ('Zindagi Na Milegi Dobara', 'ZNMD'), ('Khaab', 'Akkha'), ('Raat', 'Gulaab Gang'),
    ('Jeena', 'Har Ek Friend'), ('O Re Kimmavandana', 'Kaisi Dilli Kudhu'), ('Barkhaa', 'Barkhaa'),
    ('Saugandh', 'Saugandh'), ('Ishq Ki Boond', 'Haunted'), ('Maula', 'Ek Thi Daayan')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'neutral', 'genre': 'bollywood'})

# Bollywood Upset (20)
for s, a in [
    ('Channa Mereya', 'Ae Dil Hai Mushkil'), ('Tum Hi Ho', 'Aashiqui 2'), ('Kabira', 'Yeh Jawaani'),
    ('Saiyaan', 'Kailash Kher'), ('Woh', 'Raaz'), ('Mitti Di Khushboo', 'Ayushmann'), ('Piyu Bole', 'Parades'),
    ('Kuch Is Tara', 'Aamir'), ('Judai', 'Alka Yagnik'), ('Aashiqui', 'Aashiqui'), ('Mere Haath Mein', 'Fanaa'),
    ('Chura Liya Hai Tumne', 'Yaadon Ki Baaraat'), ('Jab Koi Baat Bigad Jaye', 'Jurm'),
    ('Mere Sapno Ki Rani', 'Aradhana'), ('Zindagi Na Milegi Dobara', 'ZNMD'),
    ('Zindagi Ek Safar Hai Suhaana', 'Andaz Apna Apna'), ('Dil Ke Jharokhe Mein', 'Brahmarshi'),
    ('Ek Din Bik Jayega', 'Karam'), ('Koi Raat Ri', 'Dulhan Wahi Jo Piya'), ('Mere Paas Maa Hai', 'Raoti')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'upset', 'genre': 'bollywood'})

# Punjabi Happy (20)
for s, a in [
    ('Brown Munde', 'AP Dhillon'), ('Dil Dil Pakistan', 'Junaid Jamshed'), ('Nazar', 'Guru Randhawa'),
    ('High Rated Gabru', 'Guru Randhawa'), ('Mundian To Bach Ke', 'Panjabi MC'), ('Bhangra Bhangra', 'Panjabi MC'),
    ('Jee Lo Dil', 'Yo Yo Honey Singh'), ('Blue Eyes', 'Yo Yo Honey Singh'), ('Love Dose', 'Yo Yo Honey Singh'),
    ('Daru Desi', 'Kamal Khaira'), ('Gurmukh', 'Guru Randhawa'), ('Tere Te', 'Guru Randhawa'),
    ('Sakhiyaan', 'Manmohan Waris'), ('Viah', 'Kamal Heer'), ('Makhna', 'Yo Yo Honey Singh'),
    ('One Two Three Four', 'Garry Sandhu'), ('Intzaar', 'Garry Sandhu'), ('Akhri Raasta', 'Jasbir Jassi'),
    ('Dulhan', 'Harbhajan Mann'), ('Kurmai', 'Kulwinder Dhillon')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'happy', 'genre': 'punjabi'})

# Punjabi Sad (20)
for s, a in [
    ('Akhri Raasta', 'Jasbir Jassi'), ('Dulhan', 'Harbhajan Mann'), ('Kurmai', 'Kulwinder Dhillon'),
    ('Saath', 'Amrinder Gill'), ('Musafir', 'Atif Aslam'), ('Tere Bin', 'Simmba'), ('Judai', 'Alka Yagnik'),
    ('Mitti Da Bhasma', 'Nusrat Fateh Ali Khan'), ('Allah Hoo', 'Nusrat Fateh Ali Khan'),
    ('Dil Tod Ke', 'Afsana Khan'), ('Ranjha', 'Shershaah'), ('Soch', 'Hardy Sandhu'),
    ('Teri Khatir', 'Gurdas Maan'), ('Dil Da Mamla Hai', 'Gurdas Maan'), ('Mere Yaar', 'Gurdas Maan'),
    ('Lahore', 'Amrinder Gill'), ('Wakhra', 'Nawab'), ('Patola', 'Guru Randhawa'), ('Saath', 'Amrinder Gill'),
    ('Musafir', 'Atif Aslam')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'sad', 'genre': 'punjabi'})

# Punjabi Surprise (20)
for s, a in [
    ('Kurta Pajama', 'Kulwinder Dhillon'), ('Nach Di Aal', 'Kulwinder Dhillon'), ('Aashiq Banaya', 'Neha Kakkar'),
    ('Ghungroo', 'War'), ('High Rated Gabru', 'Guru Randhawa'), ('Nazar', 'Guru Randhawa'), ('Tere Te', 'Guru Randhawa'),
    ('Gurmukh', 'Guru Randhawa'), ('Sakhiyaan', 'Manmohan Waris'), ('Viah', 'Kamal Heer'), ('Brown Munde', 'AP Dhillon'),
    ('Mundian To Bach Ke', 'Panjabi MC'), ('Jee Lo Dil', 'Yo Yo Honey Singh'), ('Blue Eyes', 'Yo Yo Honey Singh'),
    ('Love Dose', 'Yo Yo Honey Singh'), ('Daru Desi', 'Kamal Khaira'), ('Makhna', 'Yo Yo Honey Singh'),
    ('One Two Three Four', 'Garry Sandhu'), ('Intzaar', 'Garry Sandhu'), ('Kurta', 'Jasbir Jassi')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'surprise', 'genre': 'punjabi'})

# Punjabi Angry (20)
for s, a in [
    ('Warning', 'Shubh'), ('Baller', 'Shubh'), ('Makhna', 'Drive'), ('Power', 'Parmex'), ('Ghutna', 'Shubh'),
    ('No Love', 'Shubh'), ('Daaru', 'Jatta'), ('Red', 'Karan Aujla'), ('Warning', 'Shubh'), ('Baller', 'Shubh'),
    ('Makhna', 'Drive'), ('Power', 'Parmex'), ('Ghutna', 'Shubh'), ('No Love', 'Shubh'), ('Daaru', 'Jatta'),
    ('Red', 'Karan Aujla'), ('Warning', 'Shubh'), ('Baller', 'Shubh'), ('Makhna', 'Drive'), ('Power', 'Parmex')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'angry', 'genre': 'punjabi'})

# Punjabi Neutral (20)
for s, a in [
    ('Raanjhanaa', 'Raanjhanaa'), ('Nazar', 'Guru Randhawa'), ('High Rated Gabru', 'Guru Randhawa'),
    ('Mundian To Bach Ke', 'Panjabi MC'), ('Gurmukh', 'Guru Randhawa'), ('Tere Te', 'Guru Randhawa'),
    ('Sakhiyaan', 'Manmohan Waris'), ('Viah', 'Kamal Heer'), ('Brown Munde', 'AP Dhillon'),
    ('Jee Lo Dil', 'Yo Yo Honey Singh'), ('Blue Eyes', 'Yo Yo Honey Singh'), ('Love Dose', 'Yo Yo Honey Singh'),
    ('Daru Desi', 'Kamal Khaira'), ('Makhna', 'Yo Yo Honey Singh'), ('One Two Three Four', 'Garry Sandhu'),
    ('Intzaar', 'Garry Sandhu'), ('Akhri Raasta', 'Jasbir Jassi'), ('Dulhan', 'Harbhajan Mann'),
    ('Kurmai', 'Kulwinder Dhillon'), ('Saath', 'Amrinder Gill')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'neutral', 'genre': 'punjabi'})

# Punjabi Upset (20)
for s, a in [
    ('Akhri Raasta', 'Jasbir Jassi'), ('Dulhan', 'Harbhajan Mann'), ('Kurmai', 'Kulwinder Dhillon'),
    ('Saath', 'Amrinder Gill'), ('Musafir', 'Atif Aslam'), ('Tere Bin', 'Simmba'), ('Judai', 'Alka Yagnik'),
    ('Mitti Da Bhasma', 'Nusrat'), ('Allah Hoo', 'Nusrat'), ('Dil Tod Ke', 'Afsana Khan'),
    ('Ranjha', 'Shershaah'), ('Soch', 'Hardy Sandhu'), ('Teri Khatir', 'Gurdas Maan'),
    ('Dil Da Mamla Hai', 'Gurdas Maan'), ('Mere Yaar', 'Gurdas Maan'), ('Lahore', 'Amrinder Gill'),
    ('Wakhra', 'Nawab'), ('Patola', 'Guru Randhawa'), ('Saath', 'Amrinder Gill'), ('Musafir', 'Atif Aslam')
]:
    songs.append({'song_name': s, 'artist': a, 'emotion': 'upset', 'genre': 'punjabi'})

# Save to Excel
df = pd.DataFrame(songs)
df.to_excel('songs_dataset.xlsx', index=False)
print(f'Created: {len(df)} songs in songs_dataset.xlsx')
print(df.groupby(['emotion', 'genre']).size())
