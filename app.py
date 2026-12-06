
import streamlit as st
import tempfile

from pathlib import Path

from docuforge.converters.pdf_to_md import (
    convert_pdf_to_markdown
)

from docuforge.core.file_handler import (
    validate_pdf,
    get_output_filename
)


st.set_page_config(
    page_title="DocuForge",
    page_icon="📄",
    layout="wide"
)


# Header
st.title("📄 DocuForge")
st.subheader("PDF to Markdown Converter")

st.caption(
    "Convert your documents locally. "
    "Your files are never uploaded to external services."
)

st.divider()


# Upload PDF
uploaded_file = st.file_uploader(
    "Drag and drop your PDF here",
    type=["pdf"],
    accept_multiple_files=False
)


if uploaded_file:

    st.success(f"Selected: {uploaded_file.name}")

    if st.button("Convert to Markdown", type="primary"):

        try:
            with st.spinner("Converting your PDF..."):

                pdf_content = uploaded_file.getvalue()

                validate_pdf(
                    uploaded_file.name,
                    pdf_content
                )

                # Temporary PDF file
                with tempfile.TemporaryDirectory() as temp_dir:

                    pdf_path = Path(temp_dir) / uploaded_file.name

                    pdf_path.write_bytes(pdf_content)

                    markdown = convert_pdf_to_markdown(
                        pdf_path
                    )

                output_filename = get_output_filename(
                    uploaded_file.name
                )

                st.session_state["markdown"] = markdown
                st.session_state["output_filename"] = output_filename

            st.success("Conversion completed successfully!")

        except Exception as error:
            st.error(f"Conversion failed: {error}")


# Preview and download
if "markdown" in st.session_state:

    st.divider()

    st.subheader("Markdown Preview")

    markdown = st.session_state["markdown"]

    st.text_area(
        "Generated Markdown",
        value=markdown,
        height=400
    )

    st.download_button(
        label="Download Markdown",
        data=markdown,
        file_name=st.session_state["output_filename"],
        mime="text/markdown",
        type="primary"
    )
