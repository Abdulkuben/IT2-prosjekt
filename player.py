class Player:
    def __init__(self, navn:str,):
        self._navn = navn
        self._poeng = 0
    
    def leggTilPoeng(self):
        self._poeng += 1
    
    def hentPoeng (self):
        return self._poeng
  
  
    