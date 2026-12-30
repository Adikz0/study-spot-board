CREATE TABLE spots (
	id serial PRIMARY KEY,
	spot TEXT NOT NULL,
	rating INT NOT NULL CHECK (rating BETWEEN 1 AND 5),
	comment TEXT  
);