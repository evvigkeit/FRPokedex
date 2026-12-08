from enum import Enum
from fastapi.responses import RedirectResponse
from urllib.parse import urlencode, urlparse, parse_qs

import functools
import psycopg2


class RegError(str, Enum):
    
    # AUTHORIZATION ERRORS
    
    WRONG_PASSWORD = "Oops, wrong password!"
    INVALID_USER = "Oops, that user doesn't exist!"
    
    # REGISTRATION DB ERRORS
    
    USERNAME_TAKEN = "Oops, that username is already taken!"
    EMAIL_TAKEN = "A user with that email already exists!"
    PHONE_TAKEN = "A user with that phone already exists!"
    
    # REGISTRATION DATA FORMAT ERRORS
    
    PHONE_FORMAT = "The phone number doesn't match the required format!"
    PASSWORD_MISMATCH = "The passwords don't match! Let's try again!"
    PASSWORD_NO_DIGIT = "Password must contain a digit!"
    PASSWORD_NO_LOWERCASE = "Password must contain a lowercase latin letter!"
    PASSWORD_NO_UPPERCASE = "Password must contain an uppercase latin letter!"
    PASSWORD_NO_SYMBOL = "Password must contain a special symbol!"
    PASSWORD_UNKNOWN_SYMBOL = "Password can contain only digits, latin letters and special symbols!"
    
    
class DatabaseError(Exception):
    pass


class HandleErrors():

    def db_err(func):
        @functools.wraps(func)
        def wrapper(request, *args, **kwargs):
            try:
                return func(request, *args, **kwargs)
            
            except DatabaseError as e:
                
                referer = request.headers.get("referer")
                error = '?' + urlencode({"error": "db"})
                                        
                if referer:
                    error_param = parse_qs(urlparse(referer).query)
                    print(error_param)
                    if error_param:
                        if error_param.get('error') and ('db' in error_param['error']):
                            error = ''
                        else:
                            error = '&' + error[1:]
                    response = RedirectResponse(url=f'{referer}{error}', status_code=303)
                else:
                    response = RedirectResponse(url=f'/{error}', status_code=303)
                    
                response.set_cookie(key='error', value='db', max_age=5)
            return response
        
        return wrapper
    
    
    def psycopg2_err(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            
            except psycopg2.Error as err:
                err_description = f"Database query failed: \n{err}"
                print(err_description)
                raise DatabaseError(err_description) from err
        
        return wrapper