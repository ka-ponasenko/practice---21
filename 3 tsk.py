import time
from typing import List, Optional, Union

class Track:
    """Represents a single music track with playback control."""
    
    def __init__(self, title: str, duration_sec: int, artist: str, album: str, year: int) -> None:
        """
        Initialize a new Track object.
        
        Args:
            title: Name of the track
            duration_sec: Length of the track in seconds
            artist: Name of the musician/band
            album: Album this track belongs to
            year: Release year of the album
        """
        self.title = title
        self.duration_sec = duration_sec
        self.artist = artist
        self.album = album
        self.year = year
        
        self.is_playing: bool = False
        self.is_paused: bool = False
        self.current_pos: int = 0
        self.start_time: Optional[float] = None
    
    def play(self) -> None:
        """
        Start or resume playing the track from current position.
        
        If track is paused, resumes from where it stopped.
        If track is stopped, starts from beginning.
        
        Returns:
            None
        """
        if self.is_playing and not self.is_paused:
            print(f"▶ Already playing: {self.title}")
            return
        
        if self.is_paused:
            self.is_paused = False
            self.is_playing = True
            self.start_time = time.time() - self.current_pos
            print(f"▶ Resumed: {self.title} at {self._format_pos()}")
        else:
            self.is_playing = True
            self.is_paused = False
            self.current_pos = 0
            self.start_time = time.time()
            print(f"▶ Playing: {self.title} - {self.artist}")
    
    def pause(self) -> None:
        """
        Pause the currently playing track and save current position.
        
        Only works if track is currently playing (not already paused or stopped).
        
        Returns:
            None
        """
        if self.is_playing and not self.is_paused:
            self.is_paused = True
            self.is_playing = False
            if self.start_time:
                self.current_pos += time.time() - self.start_time
            print(f"⏸ Paused: {self.title} at {self._format_pos()}")
        else:
            print(f"⚠ Cannot pause: {self.title} is not playing")
    
    def stop(self) -> None:
        """
        Stop playback and reset position to the beginning.
        
        Returns:
            None
        """
        if self.is_playing or self.is_paused:
            self.is_playing = False
            self.is_paused = False
            self.current_pos = 0
            self.start_time = None
            print(f"⏹ Stopped: {self.title}")
    
    def seek(self, seconds: int) -> None:
        """
        Jump to a specific position in the track.
        
        Args:
            seconds: Target position in seconds (will be clamped to 0..duration_sec)
        
        Returns:
            None
        """
        if seconds < 0:
            seconds = 0
        if seconds > self.duration_sec:
            seconds = self.duration_sec
        
        was_playing = self.is_playing and not self.is_paused
        
        if was_playing:
            self.pause()
        
        self.current_pos = seconds
        
        if was_playing:
            self.is_playing = True
            self.is_paused = False
            self.start_time = time.time()
        
        print(f"↺ Seek to {self._format_pos()}")
    
    def _format_pos(self, pos: Optional[float] = None) -> str:
        """
        Format time position as MM:SS.
        
        Args:
            pos: Position in seconds (if None, uses current_pos)
        
        Returns:
            Formatted time string in MM:SS format (e.g., "03:45")
        """
        if pos is None:
            pos = self.current_pos
        minutes = int(pos // 60)
        seconds = int(pos % 60)
        return f"{minutes:02d}:{seconds:02d}"
    
    def _get_current_pos(self) -> float:
        """
        Calculate current playback position in real time.
        
        Returns:
            Current position in seconds (float for precise timing)
        """
        if self.is_playing and not self.is_paused and self.start_time:
            return self.current_pos + (time.time() - self.start_time)
        return float(self.current_pos)
    
    def status(self) -> str:
        """
        Return current playback status as formatted string.
        
        Returns:
            String with current state (playing/paused/stopped), track title,
            and current/total time position
        """
        if self.is_playing and not self.is_paused:
            curr = self._get_current_pos()
            return f"🎵 Playing: {self.title} [{self._format_pos(curr)} / {self._format_pos(self.duration_sec)}]"
        elif self.is_paused:
            return f"⏸ Paused: {self.title} [{self._format_pos()} / {self._format_pos(self.duration_sec)}]"
        else:
            return f"⏹ Stopped: {self.title} [{self._format_pos(self.duration_sec)}]"
    
    def __str__(self) -> str:
        """
        Return string representation of the track.
        
        Returns:
            Human-readable track info: title, artist, year, duration
        """
        return f"{self.title} - {self.artist} ({self.year}) [{self._format_pos(self.duration_sec)}]"


class Album:
    """Represents a music album containing multiple tracks."""
    
    def __init__(self, name: str, artist: str, year: int) -> None:
        """
        Initialize a new Album object.
        
        Args:
            name: Title of the album
            artist: Name of the musician/band
            year: Release year of the album
        """
        self.name = name
        self.artist = artist
        self.year = year
        self.tracks: List[Track] = []
    
    def add_track(self, track: Track) -> None:
        """
        Add a track to the album.
        
        Args:
            track: Track object to add to album's tracklist
        
        Returns:
            None
        """
        self.tracks.append(track)
        print(f"Added '{track.title}' to '{self.name}'")
    
    def remove_track(self, title: str) -> bool:
        """
        Remove a track from album by its title.
        
        Args:
            title: Name of the track to remove (case-insensitive)
        
        Returns:
            True if track was found and removed, False otherwise
        """
        for i, t in enumerate(self.tracks):
            if t.title.lower() == title.lower():
                removed = self.tracks.pop(i)
                print(f"✖ Removed '{removed.title}' from '{self.name}'")
                return True
        print(f"⚠ Track '{title}' not found")
        return False
    
    def get_track(self, num: int) -> Optional[Track]:
        """
        Get track by its number in the album (1-based indexing).
        
        Args:
            num: Track number (1, 2, 3, ...)
        
        Returns:
            Track object if number is valid, None otherwise
        """
        if 1 <= num <= len(self.tracks):
            return self.tracks[num - 1]
        print(f"⚠ Track #{num} not found")
        return None
    
    def total_duration(self) -> int:
        """
        Calculate total duration of all tracks in album.
        
        Returns:
            Total duration in seconds (sum of all track durations)
        """
        return sum(t.duration_sec for t in self.tracks)
    
    def show_tracks(self) -> None:
        """
        Display all tracks in the album with their numbers and durations.
        
        Returns:
            None
        """
        print(f"\n {self.name} - {self.artist} ({self.year})")
        print(f"Tracks: {len(self.tracks)} | Duration: {self._format_duration()}")
        print("-" * 40)
        for i, t in enumerate(self.tracks, 1):
            print(f"{i:2}. {t}")
    
    def _format_duration(self) -> str:
        """
        Format total album duration as MM:SS.
        
        Returns:
            Formatted duration string (e.g., "12:34" for 12 minutes 34 seconds)
        """
        total = self.total_duration()
        minutes = total // 60
        seconds = total % 60
        return f"{minutes:02d}:{seconds:02d}"
    
    def play_all(self) -> None:
        """
        Play all tracks in the album sequentially.
        
        Simulates playing each track for 1 second (for demonstration).
        
        Returns:
            None
        """
        print(f"\n▶ Playing album: {self.name}")
        for i, track in enumerate(self.tracks, 1):
            print(f"\n{i}. ", end="")
            track.play()
            time.sleep(1)  
            track.stop()
        print(f"\nAlbum finished")
    
    def __str__(self) -> str:
        """
        Return string representation of the album.
        
        Returns:
            Human-readable album info: name, artist, year, track count
        """
        return f"Album: {self.name} - {self.artist} ({self.year}), {len(self.tracks)} tracks"


if __name__ == "__main__":
    t1 = Track("Bohemian Rhapsody", 355, "Queen", "Greatest Hits", 1975)
    t2 = Track("Another One Bites the Dust", 215, "Queen", "Greatest Hits", 1980)
    t3 = Track("We Will Rock You", 122, "Queen", "Greatest Hits", 1977)
    
    album = Album("Greatest Hits", "Queen", 1981)
    album.add_track(t1)
    album.add_track(t2)
    album.add_track(t3)
    
    album.show_tracks()
    
    print("\n" + "="*40)
    track = album.get_track(1)
    if track:
        track.play()
        time.sleep(1)
        track.pause()
        time.sleep(1)
        track.play()
        time.sleep(1)
        track.seek(180)
        time.sleep(1)
        track.stop()
        print(track.status())
    
    print("\n" + "="*40)
    album.play_all()