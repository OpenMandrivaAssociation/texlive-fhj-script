%global tl_name fhj-script
%global tl_revision 79844

Name:		texlive-%{tl_name}
Epoch:		1
Version:	4.3b
Release:	%{tl_revision}.1
Summary:	Classes and packages for formatting documents for FH JOANNEUM
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/fhj-script
License:	lppl1.3
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/fhj-script.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/fhj-script.doc.r%{tl_revision}.tar.xz
Source2:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/fhj-script.source.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This is a collection of classes and packages for the university of
applied sciences (FH JOANNEUM, Graz, Austria). It is used by the
institute for applied informatics. Mainly for creation of the master
thesis and expose. It could be also the base for other academic work
related to the study programs.

