SENTIMENT_PROMPT = """
Analyze this patient review about a doctor/healthcare service.

Review: "{review_text}"

Return ONLY valid JSON in this exact format, nothing else:
{{ 
  "sentiment": "positive" | "neutral" | "negative",
  "score": <integer 0-100, confidence/positivity score>,
  "keywords": [<2-4 key words/phrases from review that justify the sentiment>],
  "rating": <integer 1-5, inferred star rating based on tone>
}}
"""
FAQ_PROMPT = """
Generate frequently asked questions (FAQs) for a healthcare website about the topic: "{category}".

Generate exactly {count} FAQs.

Return ONLY valid JSON in this exact format, nothing else, no markdown, no explanation:
{{
  "faqs": [
    {{"question": "...", "answer": "..."}},
    ...
  ]
}}
"""

HEALTH_TIP_PROMPT = """
Generate a daily health/wellness tip for a healthcare website. Category: "{category}".

Return ONLY valid JSON in this exact format, nothing else, no markdown, no explanation:
{{
  "tip": "the wellness tip text, 1-3 sentences",
  "category": "{category}"
}}
"""

BLOG_PROMPT = """
Write a healthcare blog post about the topic: "{topic}".

Return ONLY valid JSON in this exact format, nothing else, no markdown, no explanation:
{{
  "title": "engaging blog title",
  "excerpt": "short 1-2 sentence summary",
  "content": "full blog post content, at least 300 words, well structured with paragraphs",
  "tags": ["tag1", "tag2", "tag3"]
}}
"""