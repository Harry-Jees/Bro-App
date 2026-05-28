import customtkinter as ctk
from PIL import Image, ImageOps, ImageDraw
from design.templates.theme import ROLE_COLOURS
import os

class Avatar(ctk.CTkLabel):
    def __init__(self, parent, image_path=None, size=(60, 60), role="buddy", initials="U", **kwargs):
        self.size = size
        self.role_color = ROLE_COLOURS.get(role, ROLE_COLOURS["buddy"])
        
        if image_path and os.path.exists(image_path):
            img = self._prepare_circular_image(image_path)
            ctk_img = ctk.CTkImage(light_image=img, dark_image=img, size=size)
            super().__init__(parent, image=ctk_img, text="", **kwargs)
        else:
            # Fallback to initials in a circle
            super().__init__(
                parent, 
                text=initials, 
                width=size[0], 
                height=size[1], 
                corner_radius=size[0]//2,
                fg_color=self.role_color,
                text_color="white",
                font=("Segoe UI", size[0]//3, "bold"),
                **kwargs
            )

    def _prepare_circular_image(self, path):
        img = Image.open(path).convert("RGBA")
        img = ImageOps.fit(img, self.size, centering=(0.5, 0.5))
        
        # Create mask
        mask = Image.new("L", self.size, 0)
        draw = ImageDraw.Draw(mask)
        draw.ellipse((0, 0) + self.size, fill=255)
        
        output = ImageOps.fit(img, self.size)
        output.putalpha(mask)
        return output
