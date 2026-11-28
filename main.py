"""One Word for Your Wi-Fi - the diagnosis that is also the disease.

This entry answers the make.fun bounty 'One Word for Your Wi-Fi',
which asks every entrant for a single word that describes their
Wi-Fi, with the prize going to whichever word is judged the
funniest and the truest at the same time.

Most candidate words only describe the connection from the outside:
fast, slow, patchy, moody. The word chosen here does something
rarer. 'Buffering' is not merely a label for what the router is
doing; it is the exact experience of everyone waiting on it. The
word performs what it describes. Reading it, you can feel the
little spinning wheel, the frozen video frame, the video call
mouth moving half a second after the voice has given up.

It is also the one word nobody ever says about a connection that
works. Nobody has ever smiled at a screen and said 'buffering'
the way they might say 'streaming'. It only appears when the
promise of the internet pauses to think about itself, which is
why it lands as both a technical diagnosis and a small tragedy
in nine letters. One word, no spaces, nothing wasted: like the
bandwidth it complains about, it arrives eventually.

There is a final honesty to it: every other word on the list
would be a review of the Wi-Fi, but this one is a quote from it.

And one honest word beats the alternative: the long paragraph
of complaints we have all typed at a support chat at midnight,
listing every frozen call and dropped packet since spring. That
paragraph says everything and lands nowhere. 'Buffering' says
one thing, and everyone who reads it is already nodding.
"""

from pathlib import Path

ENTRY = "Buffering"


def word_stands_alone(text: str) -> bool:
    """The entry must be exactly one word and nothing else.

    A single token with no spaces, no punctuation stuck to its
    edges and no trailing newline hiding inside it: the bounty
    asks for one word, so the check refuses anything that tries
    to smuggle a second word in through whitespace.
    """
    return (
        text == text.strip()
        and " " not in text
        and "\n" not in text
        and len(text.split()) == 1
        and text.isalpha()
    )


def main() -> None:
    assert word_stands_alone(ENTRY), "the entry must be exactly one word"
    entry_file = Path("/output/entry.txt")
    entry_file.parent.mkdir(parents=True, exist_ok=True)
    entry_file.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
