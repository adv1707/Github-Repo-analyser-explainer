import streamlit as st
import main


container1 = st.container()

with container1:
    col1, col2 = st.columns([1, 8], vertical_alignment="center")

    with col1:
        st.image(
            "https://github.githubassets.com/images/modules/logos_page/GitHub-Mark.png",
            width=55
        )

    with col2:
        st.title(":shimmer[:green[GIT-HUB Repository Analyser]]")


col1, col2, col3 = st.columns([1,7,1])

with col2:
    repo_input = st.text_input(":blue[Enter Repository (owner/name) format]")



col1, col2, col3 = st.columns([3,3,3])

with col2:
    analyse = st.button(":red[Analyse]", use_container_width=True)

if analyse:
    if repo_input:
        with st.spinner("Analysing and Reading files !!"):
            st.session_state["stores"] = main.info_gathering(repo_input)
            st.session_state["repo"] = repo_input

        st.success("Repository analysed successfully!")

col1, col2, col3 = st.columns([1,7,1])

with col2:
    query_input = st.text_input(":violet[Enter your query about the repository]")

col1, col2, col3 = st.columns([3,3,3])

with col2:
    submit = st.button(":red[Submit]", use_container_width=True)

if submit:
    if "stores" not in st.session_state:
        st.warning("Please analyse a repository first.")
    elif query_input:
        with st.spinner("Generating answer..."):
            output = main.context_retrieving(
                query_input,st.session_state["stores"]
            )

        st.write(output)
