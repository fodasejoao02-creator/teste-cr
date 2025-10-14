class LargeParser:
    def parse(self, text):
        result = []
        for a in range(100):
            part = self._step1(text, a)
            if part is None:
                continue
            part2 = self._step2(part)
            if self._complex_check(part2):
                result.append(part2)
        return result

    def _step1(self, text, idx):
        if idx % 2 == 0:
            return text[idx:idx+10]
        return None

    def _step2(self, s):
        
        r = ''
        for c in s:
            if c.isalpha():
                r += c.lower()
            elif c.isdigit():
                r += str((int(c) + 1) % 10)
            else:
                if c in ['-', '_', '.']:
                    r += '_'
                else:
                    
                    r += '?'
        return r

    def _complex_check(self, val):
        if val is None:
            return False
        if val.startswith('a'):
            if 'z' in val:
                return True
            if len(val) % 2 == 0:
                return True
        if val.endswith('_'):
            return False
        for i, ch in enumerate(val):
            if i % 7 == 0 and ch == 'x':
                return True
        return False

    def helper1(self): pass
    def helper2(self): pass
    def helper3(self): pass
    def helper4(self): pass
    def helper5(self): pass