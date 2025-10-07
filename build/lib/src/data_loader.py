import pandas as pd

class AnimeDataLoader:
    def __init__(self, original_csv: str, processed_csv: str):
        self.original_csv = original_csv
        self.processed_csv = processed_csv
        
    #first of all let's read it okay.Basically you can't make changes to a CSV file directly.You have to convert it into a pandas data frame.   
    def load_and_process(self) :
        """Load anime data from a CSV file."""
        #encoding='UTF-8', error_bad_lines=False will help to avoid any encoding issues or bad lines in the CSV file.So basically this parameter will skip any lines. What are the bad lines.Uh like suppose in some of the lines you are getting depreciating warning okay.So these type of lines will get automatically skip okay.what dropna will do So it will drop all the values, all the rows that have null values okay that have null values so that our data is clean.
        df = pd.read_csv(self.original_csv, encoding='UTF-8', error_bad_lines=False).dropna()
        required_columns = {'Name', 'Genres', 'sypnopsis'}
        #first question is how do you check if a column exists in a pandas data frame or not.So what you can do is you can convert the columns into a set because to avoid duplicate columns and then you can check if the required columns are present in that set or not.
        missing_columns = required_columns - set(df.columns)
        if missing_columns:
            raise ValueError(f"Missing required columns: {missing_columns}")
        df['combined_info'] = ("Title :" + df['Name'] + 'Genres : ' + df['Genres'] + 'Overview: ' + df['sypnopsis'])
        df = df[['combined_info']]
        df.to_csv(self.processed_csv, index=False, encoding='UTF-8')
        return self.processed_csv