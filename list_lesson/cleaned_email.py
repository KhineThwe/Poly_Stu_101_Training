#strip()  ---> removes spaces
#lower() --> lower
#clean a list of emails(remove spaces+lowercase)
emails = [' Kyaw@example.com ','Su@Example.COM','kris@Domain.com']
cleaned_email = [e.strip().lower() for e in emails]
print(cleaned_email)
