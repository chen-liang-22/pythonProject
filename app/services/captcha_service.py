"""
验证码服务
类比 Java: CaptchaController.java
"""
import io
import random
import string
from datetime import timedelta
from PIL import Image, ImageDraw, ImageFont

from app.core.config import get_settings
from app.core.redis_client import get_redis
from app.core.security import generate_uuid

settings = get_settings()


class CaptchaService:
    """验证码服务"""

    CAPTCHA_KEY_PREFIX = "oa:captcha:"

    def generate_captcha(self) -> dict:
        """
        生成验证码

        类比 Java:
        @GetMapping("/auth/captcha")
        public ApiResponse<Map<String, Object>> captcha() { ... }
        """
        result = {"enabled": settings.captcha_enabled}

        if not settings.captcha_enabled:
            return result

        # 生成随机验证码
        code = self._random_code(settings.captcha_length)
        key = generate_uuid()

        # 存储到Redis
        redis_client = get_redis()
        cache_key = self.CAPTCHA_KEY_PREFIX + key
        redis_client.setex(cache_key, settings.captcha_expire_seconds, code)

        # 生成图片Base64
        image_base64 = self._render_base64(code)
        result["key"] = key
        result["image"] = image_base64

        return result

    def verify(self, key: str, code: str) -> bool:
        """
        验证验证码

        类比 Java:
        static void verify(StringRedisTemplate template, String key, String code) { ... }
        """
        if not key or not code:
            return False

        redis_client = get_redis()
        cache_key = self.CAPTCHA_KEY_PREFIX + key
        cached = redis_client.get(cache_key)

        # 删除已使用的验证码
        redis_client.delete(cache_key)

        if not cached:
            return False

        return cached.lower() == code.lower()

    def _random_code(self, length: int) -> str:
        """生成随机数字验证码"""
        return ''.join(random.choices(string.digits, k=length))

    def _render_base64(self, code: str) -> str:
        """
        渲染验证码图片为Base64

        类比 Java:
        private String renderBase64(String code, int width, int height) { ... }
        """
        width = settings.captcha_width
        height = settings.captcha_height

        # 创建图片
        image = Image.new('RGB', (width, height), (255, 255, 255))
        draw = ImageDraw.Draw(image)

        # 尝试使用系统字体，否则使用默认字体
        try:
            font = ImageFont.truetype("arial.ttf", height - 10)
        except:
            font = ImageFont.load_default()

        # 绘制每个字符
        char_width = width // len(code)
        for i, char in enumerate(code):
            # 随机颜色
            color = (random.randint(0, 150), random.randint(0, 150), random.randint(0, 150))
            x = 10 + i * char_width
            y = 5
            draw.text((x, y), char, fill=color, font=font)

        # 添加干扰线
        for _ in range(3):
            x1 = random.randint(0, width)
            y1 = random.randint(0, height)
            x2 = random.randint(0, width)
            y2 = random.randint(0, height)
            draw.line([(x1, y1), (x2, y2)], fill=(200, 200, 200), width=1)

        # 转换为Base64
        buffer = io.BytesIO()
        image.save(buffer, format='PNG')
        import base64
        image_base64 = base64.b64encode(buffer.getvalue()).decode()
        return f"data:image/png;base64,{image_base64}"


captcha_service = CaptchaService()
