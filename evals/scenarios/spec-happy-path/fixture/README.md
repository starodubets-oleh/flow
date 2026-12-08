# Lumen API

Internal HTTP API in front of our analytics product. Customers call it with an API key.
Every customer account has a per-user rate limit (requests per minute) that today is a constant
in the code: changing it for one customer means a code change and a release (about 3 days).

Support team members handle customer tickets. Operators (on-call engineers) run production.
