import os, glob, json, time, fcntl, asyncio

SETTINGS_FILE = "/home/deck/homebrew/settings/ally-x20-rgb.json"

class Plugin:
    async def _main(self):
        self.r, self.g, self.b, self.xbox_level = 10, 6, 0, 0
        self._load_settings()
        self._apply_hardware()
        last_t = time.monotonic()
        while True:
            await asyncio.sleep(3)
            now = time.monotonic()
            if now - last_t > 6:
                await asyncio.sleep(1.5)
                self._apply_hardware()
            last_t = now

    def _load_settings(self):
        try:
            if os.path.exists(SETTINGS_FILE):
                with open(SETTINGS_FILE, "r") as f:
                    d = json.load(f)
                    self.r, self.g, self.b = int(d.get("r", 10)), int(d.get("g", 6)), int(d.get("b", 0))
                    self.xbox_level = int(d.get("xbox_level", 0))
        except Exception:
            pass

    def _save_settings(self):
        try:
            os.makedirs(os.path.dirname(SETTINGS_FILE), exist_ok=True)
            with open(SETTINGS_FILE, "w") as f:
                json.dump({"r": self.r, "g": self.g, "b": self.b, "xbox_level": self.xbox_level}, f)
        except Exception:
            pass

    def _find_hidraw(self):
        for d in glob.glob("/sys/class/hidraw/hidraw*"):
            try:
                p = os.path.realpath(d + "/device")
                if "0003:0B05:1B4C" in p and ":1.2/" in p:
                    return "/dev/" + os.path.basename(d)
            except Exception:
                continue
        return None

    def _apply_hardware(self):
        dev = self._find_hidraw()
        if not dev:
            return False
        try:
            with open(dev, "wb") as f:
                if self.xbox_level <= 0:
                    fcntl.ioctl(f, 0xC0404806, bytearray([0x5A, 0xD1, 0x09, 0x01, 0x0F] + [0]*59))
                else:
                    lvl = min(3, max(1, self.xbox_level))
                    fcntl.ioctl(f, 0xC0404806, bytearray([0x5A, 0xD1, 0x09, 0x01, 0x1F] + [0]*59))
                    time.sleep(0.03)
                    f.write(bytearray([0x5D, 0xD1, 0x20, 0x01, lvl] + [0]*59))
                time.sleep(0.03)
                rgb = [self.r, self.g, self.b] * 4
                f.write(bytearray([0x5A, 0xB3, 0x00, 0x00] + rgb + [0]*48))
                f.write(bytearray([0x5A, 0xB5] + [0]*62))
                f.write(bytearray([0x5D, 0xB3, 0x00, 0x00] + rgb + [0]*48))
                f.write(bytearray([0x5D, 0xB5] + [0]*62))
            return True
        except Exception:
            return False

    async def get_state(self):
        return {"r": self.r, "g": self.g, "b": self.b, "xbox_level": self.xbox_level}

    async def set_rgb(self, r=10, g=6, b=0):
        self.r, self.g, self.b = max(0, min(255, int(r))), max(0, min(255, int(g))), max(0, min(255, int(b)))
        self._save_settings()
        self._apply_hardware()
        return await self.get_state()

    async def set_xbox_led(self, level=0):
        self.xbox_level = max(0, min(3, int(level)))
        self._save_settings()
        self._apply_hardware()
        return await self.get_state()
