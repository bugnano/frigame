#! /usr/bin/env python
# -*- coding: ascii -*-

from __future__ import division

import sys
import os

import cairo


ImageList = [
	'blue1.png',
	'blue2.png',
	'grn1.png',
	'grn2.png',
	'brick1.png',
	'brick2.png',
	'redbrick1.png',
	'redbrick2.png',
]

FileOut = 'prova.png'


def main():
	surf = cairo.ImageSurface.create_from_png(ImageList[0])
	width = surf.get_width()
	height = surf.get_height()

	surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, width * len(ImageList), height)
	ctx = cairo.Context(surface)
	for i, e in enumerate(ImageList):
		surf = cairo.ImageSurface.create_from_png(e)
		ctx.set_source_surface(surf, width * i, 0)
		ctx.rectangle(width * i, 0, width, height)
		ctx.fill()

	surface.write_to_png(FileOut)


if __name__ == '__main__':
	main()

