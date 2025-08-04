
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from textblob import TextBlob

class ToolInput(BaseModel):
	input_text: str = Field (..., description="Input Text for sentiment analysis")
	
class TextAnalysisTool(BaseTool):

    name: str = "Text Analysis Tool"
    description: str = (
			" A tool that performs various analyses on a given Text,"
			" and sentiment analysis (polarity and subjectivity). "
		)
    def _run(self, input_text: str) -> str:
        """
		Performs analysis on the input text.
		Calculates character count, word count, checks for the presence of specified keywords,
		and performs sentiment analysis.
        """
        analysis = TextBlob(input_text)
        polarity = analysis.sentiment.polarity
            
        sentiment_label = ""
        if polarity >0.05:
            sentiment_label = "Positive"
        elif polarity < -0.05:
            sentiment_label = "Negative"
        else:
            sentiment_label = "Neutral"
        
        return sentiment_label

text_analzer_tool = TextAnalysisTool()
text_1 = "There boy always happy and joy on his attitude"
result_1 = text_analzer_tool._run(input_text=text_1)
print(f"Result, {result_1}!")