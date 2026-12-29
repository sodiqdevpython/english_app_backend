"""Lug'at rasmlari: qisqa sahna tavsifidan (list[str]) tayyor SVG yig'adigan to'plam. Tarmoq ham, AI ham kerak emas.

    from vocab.art import render
    svg = render(["bg park", "girl 300 530 wave happy", "dog 480 530 look=left", "sun 660 110"])

Til tavsifi: vocab/art/GUIDE.md.
"""
from .scene import ArtError, render

__all__ = ["ArtError", "render"]
