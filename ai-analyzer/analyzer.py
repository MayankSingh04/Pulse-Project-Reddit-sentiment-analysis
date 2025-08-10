import json
from kafka import KafkaConsumer, KafkaProducer
from transformers import pipeline

# Load a pre-trained sentiment analysis model from Hugging Face
sentiment_pipeline = pipeline("sentiment-analysis")

def json_serializer(data):
    return json.dumps(data).encode("utf-8")

def json_deserializer(data):
    return json.loads(data.decode("utf-8"))

# This service will CONSUME from one topic...
consumer = KafkaConsumer(
    'user-data',
    bootstrap_servers=['redpanda:29092'],
    value_deserializer=json_deserializer,
    auto_offset_reset='earliest'
)

# ...and PRODUCE to another topic
producer = KafkaProducer(
    bootstrap_servers=['redpanda:29092'],
    value_serializer=json_serializer
)

print("AI Analyzer service started...")
# Continuously listen for new messages from the 'user-data' topic
for message in consumer:
    user_data = message.value
    
    # --- THE ONLY CHANGE IS HERE ---
    # We get the text to analyze from the new 'source_text' field.
    text_to_analyze = user_data['source_text']
    
    print(f"--- Analyzing sentiment for: {text_to_analyze} ---")
    
    # Run the AI model on the new text
    analysis_result = sentiment_pipeline(text_to_analyze)[0]
    
    # Add the sentiment analysis to our original data
    user_data['sentiment_analysis'] = analysis_result
    
    # Publish the enriched data to a new topic
    producer.send('sentiment-results', user_data)
    
    print("Enriched data published to 'sentiment-results' topic.")