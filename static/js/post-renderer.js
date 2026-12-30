function createElement(tag, className="", text="") {
    const node = document.createElement(tag);
    node.className = className;
    node.textContent = text;
    
    return node;
}

function createPostCard(post) {
    const card = createElement("article", "post-card");

    // Thumbnail
    if (post.thumbnail) {
        const image = createElement("img", "post-thumbnail");
        image.src = post.thumbnail;
        image.alt = post.title;
        image.loading = "lazy";
        card.append(image);
    }

    // Title
    const info = createElement("div", "post-info");
    const link = createElement("a", "post-title");
    link.href = post.url;
    link.append(createElement("h2", "", post.title));

    // Info
    const meta = `${post.date} | Created by ${post.author}`;
    info.append(link, createElement("p", "info", meta));

    // Topics
    const topics = createElement("div", "post-topic");
    post.topics.forEach(topic => {topics.append(createElement("span", "", topic))})
    card.append(info, topics);

    return card;
}

export function renderPosts(container, posts) {
    if (!posts.length) {
        container.textContent = "No posts found.";
        return;
    }
    container.replaceChildren();
    posts.forEach(post => container.append(createPostCard(post)));
}

export function renderTopics(container, topics, activeTopic, onSelect) {
    container.replaceChildren();

    const displayedTopics = [
        "Anime",
        "Coding",
        "Computer Science",
        "Hobby",
        "Mathematics",
        "Sciences",
        "Traveling",
    ]
    const filteredTopics = topics.filter(topic => displayedTopics.includes(topic));

    ["", ...filteredTopics].forEach(topic => {
        const button = createElement("button", "", topic || "All");
        button.type = "button";
        button.ariaPressed = String(topic === activeTopic);
        button.onclick = () => onSelect(topic);
        container.append(button);
    })
}

export function renderPagination(container, page, totalPages, onSelect) {
    container.replaceChildren();
    if (totalPages <= 1) return;

    const prev = createElement("button", "button", "Prev");
    const next = createElement("button", "button", "Next");
    const info = createElement("span", "", `${page} of ${totalPages}`);

    prev.disabled = page === 1;
    next.disabled = page === totalPages;

    prev.onclick = () => onSelect(--page);
    next.onclick = () => onSelect(++page);

    container.append(prev, info, next);
}
