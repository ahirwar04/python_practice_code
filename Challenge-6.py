class Config:
    def __init__(self, env):
        self.env = env

    def is_prod(self):
        return self.env == "prod"

    
    
cfg = Config("dev")
print(cfg.is_prod())   # False

