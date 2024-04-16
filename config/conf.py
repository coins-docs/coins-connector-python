#!/usr/bin/env python3
# coding: utf-8
# config
import os

class Config(object):  # default config
    DEBUG = False
    # get attribute
    def __getitem__(self, key):
        return self.__getattribute__(key)


class account1Config(Config):
    # rest_url = 'https://api.pro.coins.ph'
    # stream_url = "wss://wsapi.pro.coins.ph"
    rest_url = 'https://api.9001.pl-qa.coinsxyz.me'
    stream_url = 'wss://ws.9001.pl-qa.coinsxyz.me'
    invoice_key = 'REDACTED'
    invoice_secret = 'REDACTED'
    api_key = 'REDACTED'
    secret = 'REDACTED'



class account2Config(Config):
    # rest_url = 'https://api.pro.coins.ph'
    # stream_url = "wss://wsapi.pro.coins.ph"
    rest_url = 'https://api.9001.pl-qa.coinsxyz.me'
    stream_url = 'wss://ws.9001.pl-qa.coinsxyz.me'
    invoice_key = 'REDACTED'
    invoice_secret = 'REDACTED'
    api_key = 'REDACTED'
    secret = 'REDACTED'




mapping = {
                'account1': account1Config,
                'account2': account2Config
            }


APP_ENV = os.environ.get('APP_ENV', 'account1').lower()
cf = mapping[APP_ENV]()


APP_ENV2 = os.environ.get('APP_ENV2', 'account2').lower()
cf2 = mapping[APP_ENV2]()






