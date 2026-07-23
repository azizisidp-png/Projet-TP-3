

class Config:
    Json_Sort_Key = False
    secret_key = "M1 SSIM"

class DevelopmentConfig(Config):
        active = True
        
class TestingConfig(Config):
    testing = True
    

class ProductionConfig(Config):
    DEBUG = False
    
conf_by_name = {
    'dev': DevelopmentConfig,
    'test': TestingConfig,
    'prod': ProductionConfig
}
