from pathlib import Path
import json
import random
from datetime import datetime
from nicegui import ui

DATA_DIR = Path(__file__).parent / 'data'
VOCAB_PATH = DATA_DIR / 'vocab.json'
HISTORY_PATH = Path(__file__).parent / 'history.json'
PART_COLORS = {
    'noun': 'blue',
    'verb': 'green',
    'adjective': 'orange',
    'adverb': 'purple',
    'phrase': 'teal'
}
PART_STYLE = {
    'noun': {'background': '#e8f2ff', 'border': '#3b82f6'},
    'verb': {'background': '#e6f7e8', 'border': '#16a34a'},
    'adjective': {'background': '#fff4e5', 'border': '#f97316'},
    'adverb': {'background': '#f3e8ff', 'border': '#8b5cf6'},
    'phrase': {'background': '#e0f2fe', 'border': '#0ea5e9'},
}


def load_json(path, default):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding='utf-8'))
        except json.JSONDecodeError:
            return default
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(default, indent=2, ensure_ascii=False), encoding='utf-8')
    return default


def save_json(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding='utf-8')


def filtered_vocab(vocab, direction, level_filter, part_filter, starred_only):
    filtered = []
    for word in vocab:
        if level_filter != 'All' and word['level'] != level_filter:
            continue
        if part_filter != 'All' and word['part_of_speech'] != part_filter:
            continue
        if starred_only and not word.get('starred', False):
            continue
        filtered.append(word)
    return filtered


def random_choices(correct, pool, count=4):
    options = {correct}
    while len(options) < count and pool:
        options.add(random.choice(pool))
    return random.sample(list(options), len(options))


def create_default_vocab():
    return [
        {
            'german': 'arbeiten',
            'english': 'to work',
            'part_of_speech': 'verb',
            'level': 'B1',
            'topic': 'work',
            'example_de': 'Sie arbeitet jeden Tag im Büro.',
            'example_en': 'She works in the office every day.'
        },
        {
            'german': 'das Ergebnis',
            'english': 'the result',
            'part_of_speech': 'noun',
            'level': 'B1',
            'topic': 'study',
            'example_de': 'Das Ergebnis der Prüfung war sehr gut.',
            'example_en': 'The result of the exam was very good.'
        },
        {
            'german': 'schnell',
            'english': 'quick / fast',
            'part_of_speech': 'adjective',
            'level': 'B1',
            'topic': 'daily life',
            'example_de': 'Er fährt sehr schnell.',
            'example_en': 'He drives very fast.'
        },
        {
            'german': 'die Entscheidung',
            'english': 'the decision',
            'part_of_speech': 'noun',
            'level': 'B1',
            'topic': 'work',
            'example_de': 'Die Entscheidung war schwer.',
            'example_en': 'The decision was difficult.'
        },
        {
            'german': 'verstehen',
            'english': 'to understand',
            'part_of_speech': 'verb',
            'level': 'B1',
            'topic': 'communication',
            'example_de': 'Ich verstehe die Aufgabe nicht.',
            'example_en': 'I do not understand the task.'
        },
        {
            'german': 'die Möglichkeit',
            'english': 'the possibility',
            'part_of_speech': 'noun',
            'level': 'B1',
            'topic': 'planning',
            'example_de': 'Es gibt viele Möglichkeiten.',
            'example_en': 'There are many possibilities.'
        },
        {
            'german': 'häufig',
            'english': 'frequently / often',
            'part_of_speech': 'adverb',
            'level': 'B1',
            'topic': 'daily life',
            'example_de': 'Ich gehe häufig ins Kino.',
            'example_en': 'I often go to the cinema.'
        },
        {
            'german': 'die Erfahrung',
            'english': 'the experience',
            'part_of_speech': 'noun',
            'level': 'B1',
            'topic': 'career',
            'example_de': 'Er hat viel Erfahrung in diesem Bereich.',
            'example_en': 'He has a lot of experience in this area.'
        },
        {
            'german': 'fragen',
            'english': 'to ask',
            'part_of_speech': 'verb',
            'level': 'B1',
            'topic': 'communication',
            'example_de': 'Kann ich Sie etwas fragen?',
            'example_en': 'May I ask you something?'
        },
        {
            'german': 'der Plan',
            'english': 'the plan',
            'part_of_speech': 'noun',
            'level': 'B1',
            'topic': 'planning',
            'example_de': 'Unser Plan ist klar.',
            'example_en': 'Our plan is clear.'
        },
        {
            'german': 'die Sitzung',
            'english': 'the meeting',
            'part_of_speech': 'noun',
            'level': 'B2',
            'topic': 'work',
            'example_de': 'Die Sitzung beginnt um neun Uhr.',
            'example_en': "The meeting begins at nine o'clock."
        },
        {
            'german': 'erklären',
            'english': 'to explain',
            'part_of_speech': 'verb',
            'level': 'B2',
            'topic': 'communication',
            'example_de': 'Kannst du das bitte erklären?',
            'example_en': 'Can you please explain that?'
        },
        {
            'german': 'der Bereich',
            'english': 'the area / field',
            'part_of_speech': 'noun',
            'level': 'B2',
            'topic': 'career',
            'example_de': 'Er arbeitet in einem neuen Bereich.',
            'example_en': 'He works in a new field.'
        },
        {
            'german': 'entwickeln',
            'english': 'to develop',
            'part_of_speech': 'verb',
            'level': 'B2',
            'topic': 'technology',
            'example_de': 'Die Firma entwickelt neue Software.',
            'example_en': 'The company develops new software.'
        },
        {
            'german': 'wichtig',
            'english': 'important',
            'part_of_speech': 'adjective',
            'level': 'B2',
            'topic': 'general',
            'example_de': 'Das ist eine wichtige Information.',
            'example_en': 'That is an important piece of information.'
        },
        {
            'german': 'die Leistung',
            'english': 'the performance / achievement',
            'part_of_speech': 'noun',
            'level': 'B2',
            'topic': 'work',
            'example_de': 'Seine Leistung war hervorragend.',
            'example_en': 'His performance was excellent.'
        },
        {
            'german': 'verringern',
            'english': 'to reduce',
            'part_of_speech': 'verb',
            'level': 'B2',
            'topic': 'environment',
            'example_de': 'Wir müssen unseren Verbrauch verringern.',
            'example_en': 'We need to reduce our consumption.'
        },
        {
            'german': 'die Herausforderung',
            'english': 'the challenge',
            'part_of_speech': 'noun',
            'level': 'B2',
            'topic': 'learning',
            'example_de': 'Die neue Aufgabe ist eine Herausforderung.',
            'example_en': 'The new task is a challenge.'
        },
        {
            'german': 'besser',
            'english': 'better',
            'part_of_speech': 'adjective',
            'level': 'B2',
            'topic': 'comparison',
            'example_de': 'Heute fühlt er sich besser.',
            'example_en': 'Today he feels better.'
        },
        {
            'german': 'zusammenarbeiten',
            'english': 'to collaborate',
            'part_of_speech': 'verb',
            'level': 'B2',
            'topic': 'teamwork',
            'example_de': 'Wir müssen mit anderen Abteilungen zusammenarbeiten.',
            'example_en': 'We need to collaborate with other departments.'
        }
    ]


vocab = load_json(VOCAB_PATH, create_default_vocab())
history = load_json(HISTORY_PATH, [])

state = {
    'mode': 'Flashcards',
    'direction': 'de-en',
    'level': 'All',
    'part': 'All',
    'starred_only': False,
    'current_index': 0,
    'show_translation': False,
    'quiz_word': None,
    'quiz_target': '',
    'quiz_options': [],
    'quiz_feedback': '',
    'quiz_write_mode': False
}


def save_vocab():
    save_json(VOCAB_PATH, vocab)


def save_history():
    save_json(HISTORY_PATH, history)


def record_history(entry):
    key = (entry['word'], entry['direction'])
    if entry['mode'].startswith('Quiz') and entry['result'] == 'correct':
        history[:] = [existing for existing in history if (existing['word'], existing['direction']) != key]
        save_history()
        return
    history[:] = [existing for existing in history if (existing['word'], existing['direction']) != key]
    history.append(entry)
    save_history()


def current_pool():
    return filtered_vocab(vocab, state['direction'], state['level'], state['part'], state['starred_only'])


def choose_flashcard(index=None):
    pool = current_pool()
    if not pool:
        word_label.set_text('No matching words. Adjust filters or add new words.')
        translation_label.set_text('')
        example_label.set_text('')
        progress_label.set_text('0 / 0')
        part_badge.set_text('')
        return

    if index is None:
        state['current_index'] = state['current_index'] % len(pool)
    else:
        state['current_index'] = index % len(pool)

    state['show_translation'] = False
    word = pool[state['current_index']]
    state['quiz_feedback'] = ''
    update_flashcard_view(word, pool)


def update_flashcard_view(word, pool):
    source = word['german'] if state['direction'] == 'de-en' else word['english']
    target = word['english'] if state['direction'] == 'de-en' else word['german']
    example = word['example_de'] if state['direction'] == 'de-en' else word['example_en']
    word_label.set_text(source)
    translation_label.set_text(target if state['show_translation'] else 'Tap "Show translation"')
    example_label.set_text(example)
    progress_label.set_text(f'{state["current_index"] + 1} / {len(pool)}')
    part_badge.set_text(word['part_of_speech'].capitalize())
    part_badge.props('color=' + PART_COLORS.get(word['part_of_speech'], 'gray'))
    level_badge.set_text(word['level'])
    level_badge.props('color=secondary')
    topic_badge.set_text(word.get('topic', 'general').capitalize())
    topic_badge.props('color=tertiary')
    star_button.set_text('★ Unstar' if word.get('starred', False) else '☆ Star')

    style = PART_STYLE.get(word['part_of_speech'], {'background': '#f8fafc', 'border': '#94a3b8'})
    flashcard_section.classes('shadow-lg')
    flashcard_section.style(f"background: {style['background']}; border: 2px solid {style['border']}; border-radius: 16px; padding: 18px;")


def show_translation():
    state['show_translation'] = True
    pool = current_pool()
    if not pool:
        return
    word = pool[state['current_index']]
    update_flashcard_view(word, pool)


def toggle_star():
    pool = current_pool()
    if not pool:
        return
    word = pool[state['current_index']]
    starred = not word.get('starred', False)
    word['starred'] = starred
    save_vocab()
    record_history({
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'mode': 'Star',
        'direction': state['direction'],
        'word': word['german'],
        'target': word['english'],
        'selected': '',
        'result': 'starred' if starred else 'unstarred'
    })
    ui.notify('Word starred.' if starred else 'Word unstarred.')
    update_flashcard_view(word, pool)


def flashcard_next():
    choose_flashcard(state['current_index'] + 1)


def flashcard_prev():
    choose_flashcard(state['current_index'] - 1)


def normalize_value(value):
    return value.value if hasattr(value, 'value') else value


def mode_changed(value):
    value = normalize_value(value)
    state['mode'] = value
    flashcard_section.set_visibility(value == 'Flashcards')
    quiz_section.set_visibility(value == 'Quiz')
    add_section.set_visibility(value == 'Add Word')
    history_section.set_visibility(value == 'History')
    if value == 'Flashcards':
        choose_flashcard(0)
    elif value == 'Quiz':
        refresh_quiz()
    elif value == 'History':
        refresh_history()


def change_direction(value):
    value = normalize_value(value)
    state['direction'] = value
    if state['mode'] == 'Flashcards':
        choose_flashcard(state['current_index'])
    elif state['mode'] == 'Quiz':
        refresh_quiz()


def change_filters():
    if state['mode'] == 'Flashcards':
        choose_flashcard(0)
    elif state['mode'] == 'Quiz':
        refresh_quiz()


def refresh_quiz():
    pool = current_pool()
    if not pool:
        quiz_word_label.set_text('No matching words. Adjust filters or add new words.')
        quiz_feedback_label.set_text('')
        quiz_buttons.clear()
        quiz_answer_input.set_visibility(False)
        quiz_check_button.set_visibility(False)
        quiz_buttons.set_visibility(False)
        return

    word = random.choice(pool)
    state['quiz_word'] = word
    if state['direction'] == 'de-en':
        quiz_word_label.set_text(word['german'])
        state['quiz_target'] = word['english']
        all_pool = [item['english'] for item in vocab if item['english'] != word['english']]
    else:
        quiz_word_label.set_text(word['english'])
        state['quiz_target'] = word['german']
        all_pool = [item['german'] for item in vocab if item['german'] != word['german']]

    options = random_choices(state['quiz_target'], all_pool, count=4)
    state['quiz_options'] = options
    quiz_feedback_label.set_text('Type your answer below.' if state['quiz_write_mode'] else 'Choose the best translation.')
    quiz_buttons.clear()
    if state['quiz_write_mode']:
        quiz_answer_input.value = ''
        quiz_answer_input.set_visibility(True)
        quiz_check_button.set_visibility(True)
        quiz_buttons.set_visibility(False)
    else:
        quiz_answer_input.set_visibility(False)
        quiz_check_button.set_visibility(False)
        quiz_buttons.set_visibility(True)
        for option in options:
            ui.button(option, on_click=lambda _, value=option: submit_quiz_answer(value), color='secondary', classes='w-full').style('margin: 4px 0').append_to(quiz_buttons)


def submit_quiz_answer(selection):
    correct = selection == state['quiz_target']
    result = 'correct' if correct else 'incorrect'
    feedback = '✅ Correct!' if correct else f'❌ Incorrect. Correct answer: {state["quiz_target"]}'
    quiz_feedback_label.set_text(feedback)
    record_history({
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'mode': 'Quiz',
        'direction': state['direction'],
        'word': state['quiz_word']['german'],
        'target': state['quiz_target'],
        'selected': selection,
        'result': result
    })
    ui.notify('Answer saved to history' if correct else 'Answer recorded, try next one')


def submit_written_answer():
    if state['quiz_word'] is None:
        return
    answer = quiz_answer_input.value.strip()
    if not answer:
        ui.notify('Please enter an answer.')
        return
    correct = answer.lower() == state['quiz_target'].lower()
    result = 'correct' if correct else 'incorrect'
    feedback = '✅ Correct!' if correct else f'❌ Incorrect. Correct answer: {state["quiz_target"]}'
    quiz_feedback_label.set_text(feedback)
    record_history({
        'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'mode': 'Quiz (write)',
        'direction': state['direction'],
        'word': state['quiz_word']['german'],
        'target': state['quiz_target'],
        'selected': answer,
        'result': result
    })
    ui.notify('Answer saved to history' if correct else 'Answer recorded, try next one')


def change_quiz_mode(value):
    value = normalize_value(value)
    state['quiz_write_mode'] = bool(value)
    refresh_quiz()


def refresh_history():
    history_rows = list(reversed(history))[:30]
    history_table.rows = [
        {
            'timestamp': entry['timestamp'],
            'mode': entry['mode'],
            'direction': entry['direction'],
            'word': entry['word'],
            'target': entry['target'],
            'selected': entry['selected'],
            'result': entry['result']
        }
        for entry in history_rows
    ]
    history_table.update()


def add_word():
    german = german_input.value.strip()
    english = english_input.value.strip()
    part = part_input.value
    level = level_input.value
    topic = topic_input.value.strip() or 'general'
    example_de = example_de_input.value.strip()
    example_en = example_en_input.value.strip()

    if not german or not english or not part or not level:
        ui.notify('Please complete German, English, part of speech, and level.')
        return

    new_word = {
        'german': german,
        'english': english,
        'part_of_speech': part,
        'level': level,
        'topic': topic,
        'example_de': example_de or f'Beispielsatz für {german}.',
        'example_en': example_en or f'Example sentence for {english}.'
    }

    if any(item['german'].lower() == german.lower() and item['english'].lower() == english.lower() for item in vocab):
        ui.notify('This word already exists in the list.')
        return

    vocab.append(new_word)
    save_vocab()
    german_input.value = ''
    english_input.value = ''
    topic_input.value = ''
    example_de_input.value = ''
    example_en_input.value = ''
    ui.notify('Word added successfully.')
    if state['mode'] == 'Flashcards':
        choose_flashcard(0)

with ui.header():
    ui.label('German Study App (B1/B2)').classes('text-xl font-bold')

with ui.card().tight():
    ui.label('Study mode').classes('text-lg')
    mode_select = ui.select(['Flashcards', 'Quiz', 'Add Word', 'History'], value='Flashcards', on_change=mode_changed)

with ui.row():
    with ui.column().style('min-width: 260px; max-width: 320px;'):
        ui.label('Direction').classes('text-sm')
        direction_select = ui.select(
            {'de-en': 'German → English', 'en-de': 'English → German'},
            value='de-en',
            on_change=change_direction
        )
        ui.label('Level filter').classes('text-sm')
        level_select = ui.select(['All', 'B1', 'B2'], value='All', on_change=lambda e: [state.update({'level': normalize_value(e)}), change_filters()])
        ui.label('Part of speech').classes('text-sm')
        part_select = ui.select(['All', 'noun', 'verb', 'adjective', 'adverb', 'phrase'], value='All', on_change=lambda e: [state.update({'part': normalize_value(e)}), change_filters()])
        ui.checkbox('Starred only', value=False, on_change=lambda e: [state.update({'starred_only': bool(normalize_value(e))}), change_filters()])
        ui.label('Quick stats').classes('text-sm')
        ui.markdown(f'*Vocabulary items: **{len(vocab)}***')
        ui.markdown(f'*Saved history items: **{len(history)}***')

    with ui.column().style('flex: 1;'):
        flashcard_section = ui.card()
        with flashcard_section:
            ui.label('Flashcard mode').classes('text-xl')
            ui.row().style('justify-content: space-between; align-items: center;')
            part_badge = ui.badge('', color='gray')
            level_badge = ui.badge('', color='secondary')
            topic_badge = ui.badge('', color='tertiary')
            word_label = ui.label('').classes('text-4xl font-bold')
            translation_label = ui.label('').classes('text-2xl')
            example_label = ui.label('').classes('text-sm italic')
            progress_label = ui.label('').classes('text-sm')
            ui.row().style('gap: 8px')
            ui.button('Previous', on_click=lambda _: flashcard_prev(), color='secondary')
            ui.button('Show translation', on_click=lambda _: show_translation())
            star_button = ui.button('☆ Star', on_click=lambda _: toggle_star(), color='secondary')
            ui.button('Next', on_click=lambda _: flashcard_next(), color='secondary')

        quiz_section = ui.card()
        quiz_section.set_visibility(False)
        with quiz_section:
            ui.label('Quiz mode').classes('text-xl')
            quiz_word_label = ui.label('').classes('text-3xl font-bold')
            quiz_feedback_label = ui.label('').classes('text-lg')
            ui.checkbox('Write answer?', value=False, on_change=lambda e: change_quiz_mode(e.value))
            quiz_buttons = ui.column()
            quiz_answer_input = ui.input('', placeholder='Type your answer here')
            quiz_answer_input.set_visibility(False)
            quiz_check_button = ui.button('Check answer', on_click=lambda _: submit_written_answer(), color='secondary')
            quiz_check_button.set_visibility(False)
            ui.button('New question', on_click=lambda _: refresh_quiz(), color='secondary')

        add_section = ui.card()
        add_section.set_visibility(False)
        with add_section:
            ui.label('Add a new word').classes('text-xl')
            german_input = ui.input('German word')
            english_input = ui.input('English translation')
            part_input = ui.select(['noun', 'verb', 'adjective', 'adverb', 'phrase'], label='Part of speech', value='noun')
            level_input = ui.select(['B1', 'B2'], label='Level', value='B1')
            topic_input = ui.input('Topic (optional)')
            example_de_input = ui.input('Example sentence (German)')
            example_en_input = ui.input('Example sentence (English)')
            ui.button('Save word', on_click=lambda _: add_word(), color='primary')

        history_section = ui.card()
        history_section.set_visibility(False)
        with history_section:
            ui.label('History').classes('text-xl')
            history_table = ui.table(
                columns=[
                    {'name': 'timestamp', 'label': 'Time', 'field': 'timestamp'},
                    {'name': 'direction', 'label': 'Direction', 'field': 'direction'},
                    {'name': 'word', 'label': 'Word', 'field': 'word'},
                    {'name': 'target', 'label': 'Translation', 'field': 'target'},
                    {'name': 'selected', 'label': 'Selected', 'field': 'selected'},
                    {'name': 'result', 'label': 'Result', 'field': 'result'}
                ],
                rows=[],
                row_key='timestamp',
                pagination=0
            )

choose_flashcard(0)
ui.run(title='German Study App')
