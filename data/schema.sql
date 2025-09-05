CREATE TABLE talks (id INTEGER PRIMARY KEY, title TEXT, speaker TEXT, session TEXT, year INTEGER, url TEXT);
CREATE TABLE scriptures (id INTEGER PRIMARY KEY, work TEXT, book TEXT, chapter INTEGER, verse TEXT, ref TEXT UNIQUE);
CREATE TABLE citations (id INTEGER PRIMARY KEY, scripture_id INTEGER, talk_id INTEGER, snippet TEXT);
