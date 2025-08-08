import logging
from instagrapi import Client
from typing import List, Generator
from instagrapi.types import Media
from argparse import ArgumentParser


def iter_liked_medias(cl: Client, batch_size: int = 21) -> Generator[Media, None, None]:
    last_media_pk = 0
    while True:
        medias: List[Media] = cl.liked_medias(
            amount=batch_size, last_media_pk=last_media_pk
        )

        if not medias:
            break

        for media in medias:
            yield media

        last_media_pk = medias[-1].pk


logger = logging.getLogger(__name__)


def unlike(cl: Client) -> int:
    unliked_count = 0

    try:
        for media in iter_liked_medias(cl):
            cl.media_unlike(media.id)
            logger.info(f"Unliked {media.title}")
            unliked_count += 1
    except Exception as e:
        logger.error(e)

    return unliked_count


def main():
    parser = ArgumentParser()
    parser.add_argument("-u", "--username", help="Instagram username")
    parser.add_argument("-p", "--password", help="Instagram password")
    args = parser.parse_args()

    logging.basicConfig(level=logging.INFO)
    logger.info(f"Logging started")

    cl = Client()
    cl.login(args.username, args.password)

    unliked_count = unlike(cl)
    logger.info(f"Unliked {unliked_count} media(s)")

    cl.logout()


if __name__ == "__main__":
    main()
