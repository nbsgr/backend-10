import jwt
import datetime

SECRET_KEY = "scvbfgth8rih98hh983434779521485148521551iibpiathfht"

def generate_token(email):
    payload = {
        "email": email,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(days=1),
        "iat": datetime.datetime.utcnow()
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm='HS256')
    # In PyJWT 2.x, token is a bytes object, so decode to string for return
    if isinstance(token, bytes):
        token = token.decode('utf-8')
    return token

def validate_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return payload['email']
    except jwt.ExpiredSignatureError:
        return "401"
    except Exception:
        return "401"
