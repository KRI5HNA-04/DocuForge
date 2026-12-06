
import streamlit as st
import tempfile

from pathlib import Path

from docuforge.core.document_processor import process_pdf
from docuforge.core.file_handler import (
    validate_pdf,
    get_output_filename,
)


st.set_page_config(
    page_title="DocuForge",
    page_icon="📄",
    layout="wide",
)


# Header
st.title("📄 DocuForge")
st.subheader("Document Intelligence for AI Assistants")

st.caption(
    "Extract, optimize, and analyze documents locally. "
    "No external document-processing APIs are used."
)

st.divider()


# Upload PDF
uploaded_file = st.file_uploader(
    "Drag and drop your PDF here",
    type=["pdf"],
    accept_multiple_files=False,
)


if uploaded_file:

    st.success(f"Selected: {uploaded_file.name}")

    if st.button("Process Document", type="primary"):

        try:
            with st.spinner("Processing your document..."):

                pdf_content = uploaded_file.getvalue()

                validate_pdf(
                    uploaded_file.name,
                    pdf_content,
                )

                with tempfile.TemporaryDirectory() as temp_dir:

                    pdf_path = Path(temp_dir) / uploaded_file.name

                    pdf_path.write_bytes(pdf_content)

                    result = process_pdf(pdf_path)

                output_filename = get_output_filename(
                    uploaded_file.name
                )

                # Save results in Streamlit session
                st.session_state["document_result"] = result
                st.session_state["output_filename"] = output_filename
                st.session_state["processed_filename"] = uploaded_file.name

            st.success("Document processed successfully!")

        except Exception as error:
            st.error(f"Processing failed: {error}")


# Results
if "document_result" in st.session_state:

    result = st.session_state["document_result"]

    st.divider()

    st.header("Document Analytics")

    # Metrics
    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Pages processed",
        result["total_pages"],
    )

    col2.metric(
        "Original tokens",
        f'{result["original_tokens"]:,}',
    )

    col3.metric(
        "Optimized tokens",
        f'{result["optimized_tokens"]:,}',
        delta=f'-{result["tokens_reduced"]}',
        delta_color="inverse",
    )

    col4.metric(
        "Token reduction",
        f'{result["reduction_percentage"]}%',
    )

    # Character statistics
    st.subheader("Optimization Statistics")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Original characters",
        f'{result["original_characters"]:,}',
    )

    col2.metric(
        "Optimized characters",
        f'{result["optimized_characters"]:,}',
    )

    col3.metric(
        "Characters removed",
        f'{result["characters_reduced"]:,}',
    )

    st.caption(
        "Token counts use the cl100k_base tokenizer. "
        "They are estimates and are not exact Claude or Gemini token counts."
    )

    st.divider()

    # Markdown preview
    st.header("Markdown Preview")

    original_tab, optimized_tab = st.tabs(
        ["Original Markdown", "Optimized Markdown"]
    )

    with original_tab:
        st.markdown(result["original_text"])

        st.download_button(
            "Download Original Markdown",
            data=result["original_text"],
            file_name=st.session_state["output_filename"].replace(
                ".md", "_original.md"
            ),
            mime="text/markdown",
        )

    with optimized_tab:
        st.markdown(result["optimized_text"])

        st.download_button(
            "Download Optimized Markdown",
            data=result["optimized_text"],
            file_name=st.session_state["output_filename"],
            mime="text/markdown",
            type="primary",
        )